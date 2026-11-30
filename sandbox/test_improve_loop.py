#!/usr/bin/env python3
"""scripts/improve_loop.py: the loop driver keeps its promises (item 2, 2026-10-31).

    python3 sandbox/test_improve_loop.py

No model, no server: the stub provider (offline) and injected sit functions; urllib patched to raise. Pins:
  1. a real stub dry run (default_sit -> take_snapshot_loads -> run_exam on the stub) writes ONLY inside its run dir:
     agents/<agent>/prompt.md and evals/<agent>/snapshot.json byte-identical after, results/ top level unchanged
  2. a non-stub provider without --confirm-gpu is refused BEFORE any sit
  3. the proposer sees TRAIN failures only and never an `expected` key (sentinel through run_loop, not only the helper)
  4. every iteration sits the TRAIN split only; only the two final sits carry held-out cases
  5. keep goes through loop_gate (+2 stable train gain -> keep); the final step uses --final (confirm / refuse-run)
  6. refuse-run when a stable held-out case goes down at the end; 2 refusals in a row stop the loop
  7. attempts (as-eb-improve-attempt-history): the proposer is handed what this run already tried, as a deep copy and
     only when its signature binds 4 args; a prediction file is on disk before each sit; loop_log gains problem/fixed/
     missed; a held-out or `expected` sentinel planted on the sit side reaches no attempt, prediction, log line or
     proposer input; a 3-arg proposer still runs
Each pin seen RED under a hand mutation (PR body).
"""
from __future__ import annotations
import contextlib, copy, hashlib, importlib.util, io, json, sys, tempfile, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sandbox"))
spec = importlib.util.spec_from_file_location("improve_loop", ROOT / "scripts" / "improve_loop.py")
il = importlib.util.module_from_spec(spec); spec.loader.exec_module(il)
runner, loop_gate = il.runner, il.loop_gate
FAILED: list[str] = []


def check(name, cond, detail=""):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        FAILED.append(name)


def _no_net(*a, **k):
    raise AssertionError("network call attempted")


urllib.request.urlopen = _no_net
runner.urllib.request.urlopen = _no_net
AGENT = "email-triage"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else "absent"


def make_sit(script):
    """A fake sit: `script(label, exam, agent)` -> {case id: (passed, stable)}; returns a loop-gate-ready record."""
    calls = []

    def sit(agent, exam, provider, model, loads, run_dir, label):
        calls.append({"label": label, "splits": sorted({c["split"] for c in exam["cases"]}), "prompt": agent["system_prompt"]})
        verdicts = script(label, exam, agent)
        cases = [{"id": c["id"], "split": c["split"], "passed": verdicts.get(c["id"], (True, True))[0],
                  "stable": verdicts.get(c["id"], (True, True))[1]} for c in exam["cases"]]
        rec = {"provider": provider, "model": model, "loads": loads, "temperature": 0.0, "max_tokens": 2048, "judge": None,
               "runtime": {"version": "x"}, "train_score": None, "cases": cases,
               "loop_stamp": loop_gate.compute_loop_stamp(AGENT)}
        rec["_result"] = {"cases": [dict(c, input=f"input of {c['id']}", expected={"label": "SECRET-KEY"},
                                         got={"label": "x"}, failed_checks=[{"check": "label"}]) for c in cases]}
        return rec
    return sit, calls


def main() -> int:
    exam = runner.load_exam(AGENT)
    train_ids = [c["id"] for c in exam["cases"] if c["split"] == "train"]
    held_ids = [c["id"] for c in exam["cases"] if c["split"] == "heldout"]

    # 1. real stub dry run, writes confined to the run dir
    prompt_p, snap_p = ROOT / "agents" / AGENT / "prompt.md", ROOT / "evals" / AGENT / "snapshot.json"
    before = (sha(prompt_p), sha(snap_p), sorted(p.name for p in (ROOT / "results").glob("*")) if (ROOT / "results").exists() else [])
    with tempfile.TemporaryDirectory() as td:
        with contextlib.redirect_stdout(io.StringIO()):
            final = il.run_loop(AGENT, proposer=il.load_proposer("stub:append_line"), provider="stub", model="m",
                                iterations=3, loads=3, run_dir=Path(td) / "run")
        run_files = sorted(str(p.relative_to(td)) for p in Path(td).rglob("*") if p.is_file())
        log = [json.loads(l) for l in (Path(td) / "run" / "loop_log.jsonl").read_text().splitlines()]
    after = (sha(prompt_p), sha(snap_p), sorted(p.name for p in (ROOT / "results").glob("*")) if (ROOT / "results").exists() else [])
    check("1a. stub dry run: prompt.md, snapshot.json and the results/ top level untouched", before == after,
          f"{before[:2]} vs {after[:2]}; results diff {sorted(set(after[2]) ^ set(before[2]))}")
    check("1b. its sits landed in the run dir (records + per-load files) and a log was written",
          any(f.endswith("train-baseline/record.json") for f in run_files) and any("snapshot_loads" in f for f in run_files)
          and log[0]["step"] == "baseline", str(run_files[:6]))
    check("1c. the stub cannot improve, so 2 refusals stop it and nothing is kept",
          final.get("kept") == 0 and any(e.get("stop", "").startswith("2 refusals") for e in log), str(log[-2:]))

    # 2. GPU guard
    sit, calls = make_sit(lambda label, exam, agent: {})
    refused = False
    try:
        il.run_loop(AGENT, proposer=lambda *a: {"prompt": "p"}, provider="ollama", model="m", iterations=1, loads=3,
                    run_dir=Path(tempfile.mkdtemp()), sit_fn=sit)
    except SystemExit as e:
        refused = "--confirm-gpu" in str(e)
    check("2. a real provider without --confirm-gpu is refused before any sit", refused and calls == [], str(calls))

    # 3-5. keep path: baseline fails t0,t1; candidate fixes both; final confirm
    t0, t1 = train_ids[0], train_ids[1]
    seen_inputs = []

    def proposer(agent_name, prompt, failures):
        seen_inputs.append(copy.deepcopy(failures))
        return {"prompt": prompt + "\nEDIT", "targets": [f["id"] for f in failures], "why": "test"}

    def script(label, exam, agent):
        fixed = "EDIT" in agent["system_prompt"]
        v = {} if fixed else {t0: (False, True), t1: (False, True)}
        v[held_ids[0]] = (True, True)
        return v
    sit, calls = make_sit(script)
    with tempfile.TemporaryDirectory() as td:
        final = il.run_loop(AGENT, proposer=proposer, provider="ollama", model="m", iterations=3, loads=3,
                            run_dir=Path(td), sit_fn=sit, confirm_gpu=True)
        kept_prompt = (Path(td) / "final-prompt.md").read_text() if (Path(td) / "final-prompt.md").exists() else ""
    flat = json.dumps(seen_inputs)
    check("3a. the proposer saw exactly the two train failures", seen_inputs and sorted(f["id"] for f in seen_inputs[0]) == sorted([t0, t1]),
          str(seen_inputs[:1]))
    check("3b. no `expected` key and no held-out id ever reached the proposer", "expected" not in flat and "SECRET-KEY" not in flat
          and not any(h in flat for h in held_ids), flat[:200])
    iter_calls = [c for c in calls if c["label"].startswith("train-")]
    full_calls = [c for c in calls if c["label"].startswith("full-")]
    check("4a. every iteration sat the TRAIN split only", iter_calls and all(c["splits"] == ["train"] for c in iter_calls), str(iter_calls))
    check("4b. exactly two final sits carry held-out (original prompt, then the kept prompt)",
          [c["label"] for c in full_calls] == ["full-original", "full-final"] and all("heldout" in c["splits"] for c in full_calls)
          and "EDIT" not in full_calls[0]["prompt"] and "EDIT" in full_calls[1]["prompt"], str(full_calls))
    check("5a. +2 stable train gain kept; final verdict from --final is confirm", final.get("kept") == 1
          and final.get("verdict") == "confirm" and final.get("split") == "heldout" and "EDIT" in kept_prompt, str(final))

    # 3c. the helper alone: a record + result that DO carry held-out failures and `expected` -> filtered out
    snap = {"cases": [{"id": "tr", "split": "train", "passed": False, "stable": True},
                      {"id": "ho", "split": "heldout", "passed": False, "stable": True},
                      {"id": "ok", "split": "train", "passed": True, "stable": True}]}
    res = {"cases": [{"id": "tr", "split": "train", "input": "i", "expected": {"k": "KEY"}, "got": {}, "failed_checks": []},
                     {"id": "ho", "split": "heldout", "input": "i", "expected": {"k": "KEY"}, "got": {}, "failed_checks": []},
                     {"id": "ok", "split": "train", "input": "i", "expected": {"k": "KEY"}, "got": {}, "failed_checks": []}]}
    pi = il.proposer_input(snap, res)
    check("3c. proposer_input alone drops held-out failures, passing cases and `expected`",
          [x["id"] for x in pi] == ["tr"] and "expected" not in json.dumps(pi) and "KEY" not in json.dumps(pi), str(pi))

    # 6. refuse-run: the edit fixes train but breaks a stable held-out case
    def script_bad(label, exam, agent):
        fixed = "EDIT" in agent["system_prompt"]
        v = {} if fixed else {t0: (False, True), t1: (False, True)}
        v[held_ids[0]] = (False, True) if fixed else (True, True)
        return v
    sit, calls = make_sit(script_bad)
    with tempfile.TemporaryDirectory() as td:
        final = il.run_loop(AGENT, proposer=proposer, provider="ollama", model="m", iterations=3, loads=3,
                            run_dir=Path(td), sit_fn=sit, confirm_gpu=True)
    check("6a. a held-out case broken by the kept edit -> refuse-run", final.get("verdict") == "refuse-run"
          and final.get("downs") == [held_ids[0]], str(final))
    # the proposer never sees the held-out failure that caused it
    check("6b. ... and that held-out failure never reached the proposer", held_ids[0] not in json.dumps(seen_inputs))

    attempts_checks(t0, t1, held_ids)

    print(f"\n{len(FAILED)} failed")
    return 1 if FAILED else 0


def attempts_checks(t0, t1, held_ids) -> None:
    def read_log(d: Path):
        return [json.loads(l) for l in (d / "loop_log.jsonl").read_text().splitlines()]

    # (a) + (b): step 1 fixes only t0 (net +1 -> refuse), step 2 fixes both (keep); 4-arg proposer records what it is handed
    got = []

    def proposer4(agent_name, prompt, failures, attempts=None):
        got.append(copy.deepcopy(attempts))
        n = 2 if attempts else 1
        return {"prompt": prompt + f"\nEDIT{n}", "targets": [t0, t1], "why": f"try {n}", "problem": "p-one"}

    def script_ab(label, exam, agent):
        sp = agent["system_prompt"]
        if "EDIT2" in sp:
            return {}
        v = {t0: (False, True), t1: (False, True)}
        if "EDIT1" in sp:
            v.pop(t0)
        return v
    sit, calls = make_sit(script_ab)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        il.run_loop(AGENT, proposer=proposer4, provider="ollama", model="m", iterations=3, loads=3, run_dir=td,
                    sit_fn=sit, confirm_gpu=True)
        log = read_log(td)
    steps = {e["step"]: e for e in log if isinstance(e.get("step"), int) and "verdict" in e}
    a0 = got[1][0] if len(got) > 1 and got[1] else {}
    check("a. after a refused step the next proposer call receives that attempt (step 1, refuse, the changed line)",
          len(got) >= 2 and got[0] == [] and len(got[1]) == 1 and a0.get("step") == 1 and a0.get("verdict") == "refuse"
          and "+ EDIT1" in a0.get("changed_lines", []) and a0.get("problem") == "p-one", str(got[:2]))
    check("b1. refused step: fixed [t0], missed [t1], and fixed == targets in the gate's ups",
          steps[1]["verdict"] == "refuse" and steps[1]["fixed"] == [t0] and steps[1]["missed"] == [t1]
          and steps[1]["fixed"] == [t for t in steps[1]["targets"] if t in steps[1]["ups"]], str(steps.get(1)))
    check("b2. kept step: fixed [t0, t1], missed [], problem logged; existing keys still present",
          steps[2]["verdict"] == "keep" and steps[2]["fixed"] == [t0, t1] and steps[2]["missed"] == []
          and steps[2]["problem"] == "p-one" and {"ts", "step", "targets", "why", "ups", "downs", "net"} <= set(steps[2]), str(steps.get(2)))
    check("b3. baseline/stop/final log lines gain none of the new keys",
          all(not ({"problem", "fixed", "missed"} & set(e)) for e in log if "verdict" not in e or e.get("step") in ("baseline", "final")),
          str([e for e in log if "verdict" not in e]))

    # (a3) a proposer that mutates what it is handed cannot change the loop's state: 3 steps (refuse, keep, keep)
    t2, t3 = [c["id"] for c in runner.load_exam(AGENT)["cases"] if c["split"] == "train"][2:4]
    got3 = []

    def proposer_mut(agent_name, prompt, failures, attempts=None):
        got3.append(copy.deepcopy(attempts))
        n = len(attempts) + 1
        for a in attempts:
            a["verdict"] = "MUTATED-BY-PROPOSER"
        attempts.append({"step": 99})
        return {"prompt": prompt + f"\nEDIT{n}", "targets": [t0, t1], "why": f"m{n}"}

    def script_3(label, exam, agent):
        sp = agent["system_prompt"]
        fails = {t0, t1, t2, t3}
        if "EDIT3" in sp:
            fails = set()
        elif "EDIT2" in sp:
            fails = {t2, t3}
        elif "EDIT1" in sp:
            fails = {t1, t2, t3}
        return {i: (False, True) for i in fails}
    sit, _ = make_sit(script_3)
    with tempfile.TemporaryDirectory() as td:
        il.run_loop(AGENT, proposer=proposer_mut, provider="ollama", model="m", iterations=3, loads=3, run_dir=Path(td),
                    sit_fn=sit, confirm_gpu=True)
    check("a3. the proposer got a deep copy: its in-place mutations of `attempts` never reach a later call",
          len(got3) == 3 and [a["verdict"] for a in got3[2]] == ["refuse", "keep"] and len(got3[2]) == 2, str(got3[2:]))

    # (a2) the prediction file exists before its sit, holds only the 5 keys, and is not rewritten
    seen_pred = {}

    def sit_a2_inner(agent, exam, provider, model, loads, run_dir, label):
        if label.startswith("train-cand-"):
            i = label.rsplit("-", 1)[1]
            f = run_dir / f"prediction-{i}.json"
            seen_pred[label] = (f.exists(), f.read_text() if f.exists() else None)
        return base_sit(agent, exam, provider, model, loads, run_dir, label)
    base_sit, _ = make_sit(script_ab)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        il.run_loop(AGENT, proposer=proposer4, provider="ollama", model="m", iterations=3, loads=3, run_dir=td,
                    sit_fn=sit_a2_inner, confirm_gpu=True)
        final_pred = {k: (td / f"prediction-{k.rsplit('-', 1)[1]}.json").read_text() for k in seen_pred}
    keys_ok = all(v[0] and sorted(json.loads(v[1])) == ["changed_lines", "problem", "step", "targets", "why"]
                  for v in seen_pred.values())
    check("a2. each prediction file exists before its sit with only step/problem/targets/why/changed_lines, and is never rewritten",
          len(seen_pred) >= 2 and keys_ok and all(seen_pred[k][1] == final_pred[k] for k in seen_pred), str(seen_pred))

    # (b4) input-refused: handled explicitly, no KeyError
    real_gate = il.loop_gate.gate

    def gate_refuses(*a, **k):
        raise il.loop_gate.InputRefused("stamp mismatch")
    il.loop_gate.gate = gate_refuses
    try:
        sit, _ = make_sit(script_ab)
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            il.run_loop(AGENT, proposer=proposer4, provider="ollama", model="m", iterations=1, loads=3, run_dir=td,
                        sit_fn=sit, confirm_gpu=True)
            e = [x for x in read_log(td) if x.get("verdict") == "input-refused"]
    finally:
        il.loop_gate.gate = real_gate
    check("b4. input-refused entry: fixed [], missed = targets, logged without a KeyError",
          len(e) == 1 and e[0]["fixed"] == [] and e[0]["missed"] == [t0, t1], str(e))

    # (c) sentinels planted on the SIT side: an extra held-out case that fails in baseline and passes in the
    # candidate, and an `expected` sentinel in _result
    HO, EXP = "HELDOUT-SENTINEL-4c1", "EXPECTED-SENTINEL-8d2"
    inner, _ = make_sit(script_ab)

    def sit_planted(agent, exam, provider, model, loads, run_dir, label):
        rec = inner(agent, exam, provider, model, loads, run_dir, label)
        if label.startswith("train-"):
            ok = "EDIT" in agent["system_prompt"]
            rec["cases"].append({"id": HO, "split": "heldout", "passed": ok, "stable": True})
            rec["_result"]["cases"].append({"id": HO, "split": "heldout", "passed": ok, "stable": True, "input": HO,
                                            "expected": {"k": EXP}, "got": {"k": HO}, "failed_checks": [{"check": HO}]})
            for c in rec["_result"]["cases"]:
                c["expected"] = {"k": EXP}
        return rec
    seen = []

    def proposer_c(agent_name, prompt, failures, attempts=None):
        seen.append(json.dumps([failures, attempts]))
        return proposer4(agent_name, prompt, failures, attempts)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        il.run_loop(AGENT, proposer=proposer_c, provider="ollama", model="m", iterations=3, loads=3, run_dir=td,
                    sit_fn=sit_planted, confirm_gpu=True)
        blobs = [p.read_text() for p in td.glob("prediction-*.json")] + [(td / "loop_log.jsonl").read_text()]
        n_pred = len(list(td.glob("prediction-*.json")))
    blob = "\n".join(seen + blobs)
    check("c1. attempts exist and are non-empty (the sentinel check cannot pass vacuously)",
          n_pred >= 2 and any('"step": 1' in s_ for s_ in seen), f"{n_pred} predictions; {seen[-1:]}")
    check("c2. no held-out sentinel and no `expected` sentinel in any proposer input, prediction file or loop_log line",
          HO not in blob and EXP not in blob and "expected" not in blob, blob[:300])

    # (f) a proposer self-rejection (why 'rejected: ...', prompt unchanged) is still sat and is an attempt entry
    seen_f = []

    def proposer_rej(agent_name, prompt, failures, attempts=None):
        seen_f.append(copy.deepcopy(attempts))
        return {"prompt": prompt, "targets": [], "why": "rejected: no change; test"}
    sit, calls_f = make_sit(script_ab)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        il.run_loop(AGENT, proposer=proposer_rej, provider="ollama", model="m", iterations=3, loads=3, run_dir=td,
                    sit_fn=sit, confirm_gpu=True)
        pred1 = json.loads((td / "prediction-1.json").read_text()) if (td / "prediction-1.json").exists() else {}
    r0 = seen_f[1][0] if len(seen_f) > 1 and seen_f[1] else {}
    check("f. a self-rejected step is sat, has a prediction file, and reaches the next call as a refuse entry with changed_lines []",
          "train-cand-1" in [c["label"] for c in calls_f] and pred1.get("changed_lines") == [] and r0.get("step") == 1
          and r0.get("verdict") == "refuse" and r0.get("changed_lines") == [] and r0.get("why", "").startswith("rejected:"),
          f"{[c['label'] for c in calls_f]} {pred1} {r0}")

    # (e) a 3-arg proposer still runs end to end
    def proposer3(agent_name, prompt, failures):
        return {"prompt": prompt + "\nEDIT2", "targets": [t0, t1], "why": "three"}
    sit, _ = make_sit(script_ab)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        final = il.run_loop(AGENT, proposer=proposer3, provider="ollama", model="m", iterations=2, loads=3, run_dir=td,
                            sit_fn=sit, confirm_gpu=True)
        e = [x for x in read_log(td) if x.get("verdict") == "keep"]
    check("e. a three-argument proposer runs end to end through run_loop (kept, problem None)",
          final.get("kept") == 1 and len(e) == 1 and e[0]["problem"] is None, str(final))

    # (e2) a real TypeError inside a 4-arg proposer is not swallowed
    def proposer_boom(agent_name, prompt, failures, attempts=None):
        if attempts is not None:  # a retry with 3 args (attempts=None) would succeed and hide the bug
            raise TypeError("real bug inside the proposer")
        return {"prompt": prompt + "\nEDIT1", "targets": [], "why": "retried"}
    sit, _ = make_sit(script_ab)
    err = None
    try:
        il.run_loop(AGENT, proposer=proposer_boom, provider="ollama", model="m", iterations=1, loads=3,
                    run_dir=Path(tempfile.mkdtemp()), sit_fn=sit, confirm_gpu=True)
    except TypeError as ex:
        err = ex
    check("e2. a TypeError raised inside the proposer propagates (no try/except TypeError around the call)",
          err is not None and "real bug" in str(err), repr(err))


if __name__ == "__main__":
    sys.exit(main())
