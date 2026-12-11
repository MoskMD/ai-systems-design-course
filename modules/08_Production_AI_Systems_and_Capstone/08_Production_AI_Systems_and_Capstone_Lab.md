# Module 08: AI Systems: Production Readiness and Operations — Laboratory

Last updated: 2026-12-04

> **Status:** Ready for Students

## Goal

- Assessment of which **requirements** for a declared application use are met, unmet or unverified, including whether the application reports an unsuccessful stop without presenting it as a successful result.
- Evaluation of whether a justified **candidate configuration** reduces whole-task resource use relative to the **experiment baseline** while preserving task accomplishment, response quality and read-only permissions and meeting the declared limits on **task completion time** and on the **human evaluator**’s effort to judge each returned response.
- Assessment of whether the **canonical knowledge collection** can be restored from a **backup** and the rebuilt graph supports the expected read-only **graph query**.
- Justification of a recommendation to continue, change or restrict the declared application use, with separate conclusions for model-backed answering and the recovered graph capability.

## Tasks

- Observe and evaluate a read-only model-backed attempt.
- Determine whether the recorded requests justify a **configuration comparison**.
- Check **data restoration**, a fresh **graph query**, and stopping after a controlled model-access failure.
- Justify a recommendation and prepare the report for submission.

## Expected result

A Ukrainian report records the actual attempt, separate human judgments and execution results, the comparison decision, the recovery and stopping checks, and the recommendation. The submission includes the report and the result of verification against the student's final commit. Unavailable observations remain explicitly unverified.

## Expected competencies

- Interpret a **bounded model request** and the corresponding **execution trace** without treating either as a human judgment.
- Judge whether a change is justified without treating repetition of source evidence as repetition of an operation result.
- Distinguish a recorded stop from a **refusal**, and a recovered **graph query** from recovery of model-backed answering.

## Prerequisites

- The `uv` environment from Laboratory 07. Student Step 1 also requires authenticated AGY access. Check that `agy models` lists `gemini-4-hydrogen-low`; a listing does not establish that no-cost access is available. If the model is unavailable or no-cost access is exhausted, stop the model-backed attempt and record what could not be verified. Do not buy credits or retry to obtain a different result. Student Step 3 does not require AGY access.

## Starting state

Use the synchronized `training-project` directory and the unchanged teaching resource `cases/lab07/accessible-passages.json`. Use unused output directories. The commands below do not reuse or overwrite the Laboratory 07 attempt.

### Personal branch

Start from `main`, synchronized with the course repository.This lab uses the course materials, not the results from your Laboratory 07 branch. Replace `STUDENT-ID` with your identifier. Create the branch only from a clean working tree. If `lab08/STUDENT-ID` already exists, do not recreate it: run `git switch lab08/STUDENT-ID` and check its name.

```text
git switch main
git fetch upstream
git merge --ff-only upstream/main
git switch -c lab08/STUDENT-ID
git branch --show-current
```

Run the commands one at a time. Stop if a command fails. Continue only if `git branch --show-current` shows `lab08/STUDENT-ID`.

### Report initialization

Read the [Laboratory standing rules](../../LABORATORY_STANDING_RULES.md). From `training-project`, initialize `reports/lab08/REPORT.md` from `fixtures/lab08/REPORT.md` and create `reports/lab08/screenshots`:

```text
uv run --locked learning-project lab08 init-report --report-dir reports/lab08
```

Save all checkpoint screenshots in `reports/lab08/screenshots`. Show the actual result or the reason a check could not run, with your operating-system account or GitHub login and the system date visible. Keep the named screenshot even when the result is unverified; show the observed error or missing prerequisite, not an invented result.

## Steps

### Student Step 1 — Observe one read-only attempt

Begin one local attempt to explain why a **query embedding** is needed for **embedding-based retrieval**. Use the adaptive path from Laboratory 07: the model proposes operations, and the application checks whether each operation is permitted. The local application uses an external model through AGY. The exercise does not change the **canonical knowledge collection**.

Run the commands from the `training-project` directory.

```text
uv run --locked learning-project lab07 run-first-action --model gemini-4-hydrogen-low --output-dir reports/lab08/first-read
```

In `reports/lab08/first-read/trace.json`, check the requested operation, permission decision, executed input and returned candidates. Continue only if the command succeeds and the trace shows an allowed retrieval with `status: candidates returned`. Otherwise preserve the available files and record where the attempt stopped. Do not retry to replace an unfavorable result.

```text
uv run --locked learning-project lab07 continue-adaptive --first-action-dir reports/lab08/first-read --model gemini-4-hydrogen-low --output-dir reports/lab08/adaptive
```

In `reports/lab08/adaptive/`, inspect `run-metadata.json` for the final execution status. Follow `decision-N/trace.json` in order to distinguish the requested operation, permission decision and returned result. If generation returned a structured outcome, read `decision-N/generation/outcome.json` and use `decision-N/generation/request.json` from that same decision to identify the **supplied source evidence**. The request shows what the model received; the outcome shows what it returned. Neither file is a human judgment of the answer.

**Expected result for Student Step 1:** One recorded attempt, with its actual execution status and any returned outcome. A stop after generation does not erase the returned explanation. A stop without generation does not produce an explanation or a **refusal**. Preserve the actual outcome and any recorded failure. Do not infer response quality or task accomplishment from the command exit code or the stop status. Capture `01-read-only-attempt.png`.

### Student Step 2 — Check whether a configuration change is justified

Use the recorded adaptive attempt from Student Step 1 as a diagnostic case, not as evidence that the application is ready for continued use. If the attempt produced fewer than two action-selection requests in `reports/lab08/adaptive/`, record that the check could not establish whether the next request repeats an earlier operation result. Do not replace the attempt to obtain a preferred result.

Read `decision-N/request.json` in decision order. For each consecutive pair, compare the `task-progress data` inside `task instruction`. When the later request has a `generation return`, compare it with `generation/outcome.json` under the preceding decision. If you cannot read that outcome, record the comparison of the operation result as unverified for that pair. Compare `supplied source evidence` separately: repeating a source passage is not the same as repeating an operation result.

Record what repeated and what changed. Repetition across requests is not sufficient: the model may need the result again if the later request has no other copy or equivalent information. If only the later request includes the explanation, replacing it with a completion flag removes information from a new operation result. If inspection finds no removable repetition, record why no comparison is needed; this completes Student Step 2. If the available records do not establish whether a repetition is removable, record that the comparison could not be justified and continue to Student Step 3.

**Conditional configuration comparison.** Proceed only if the recorded request shows a removable repetition. In the configuration section of `reports/lab08/REPORT.md`, cite the request and name both the field to remove and the information the next decision will still receive. Keep the original `platform/learning_project/lab07_loop.py` as the **experiment baseline**. In a separate local copy, change only the action-selection request construction in `continue_adaptive` so the **candidate configuration** omits the identified repetition where the equivalent information is still available. Do not change task instructions, operation permissions, supplied source evidence, generation requests, or the scoring criteria. Check the change first on the diagnostic case; use the resulting request records to confirm that only the identified repetition was removed. Do not use that case to claim a benefit.

Before opening the **held-out cases**, record the two source revisions, the chosen whole-task resource measure and the **acceptance conditions** in the same report section. Set a maximum **task completion time** and a maximum time for the **human evaluator** to judge each returned response. Obtain the **held-out case** from the instructor with its judging basis, neither used to choose the change. Use the same case inputs, source version, model, and permissions for both configurations. If the case or no-cost model access are unavailable, or the diagnostic check fails, record why the comparison is unverified and continue to Student Step 3. Do not buy credits or retry for a preferred outcome.

For the instructor-supplied case `held-out-01`, save the supplied `accessible-passages.json` at `cases/lab07/accessible-passages.json` in each of the two disposable `training-project` copies. Verify that the two installed files are byte-identical; do not replace the resource in your original workspace. Use the two Student Step 1 commands once per configuration from its own copy, with fresh output directories. Continue after the first command only when the Student Step 1 condition holds. Preserve all request, execution and outcome records. If the **experiment baseline** does not reproduce the identified repetition on the held-out run, record that the effect of removing it was not verified.

Measure each attempt from preparation of the case through its terminal status, including initial retrieval and any retries actually made. Record model invocations and provider-reported tokens when available for all included calls; an unavailable total is unknown. Apply the Student Step 5 judging procedure separately to each result and time each judgment. Report lower resource use only if the chosen measure decreased on the compared cases, with no loss of task accomplishment, response quality or read-only permissions and with both time limits met. Missing or incomparable evidence cannot support recommending the change.

**Expected result for Student Step 2:** A justified decision not to compare, a comparison with observed results, or an explicit record of what prevented a conclusion. Capture `02-request-inspection.png` showing the evidence for the decision and, if performed, the comparison result.

### Student Step 3 — Restore the collection, rebuild the graph, and run a fresh query

The course supplies a **backup** of the Laboratory 06 **canonical knowledge collection**, version `lab06-teaching-v1`, at `cases/lab08/backup/lab06-teaching-v1/accepted.json`. Use it only for **data restoration**, not as **supplied source evidence** for an answer. This step makes no model call and can be performed even if the model-backed attempt could not run.

Run the commands from `training-project`, one at a time, in PowerShell or a Linux/macOS shell. The first command checks the **backup**, creates `reports/lab08/recovery/` only if it does not already exist, copies the collection there and checks that the restored file matches the **backup** byte for byte. The commands do not use or modify `student/lab06-collection/`. To repeat the check, use a fresh workspace. If any command fails, stop this check and record the error; do not continue with a graph or query result left by an earlier run.

```text
uv run --locked python -E -c "from hashlib import sha256; from pathlib import Path; source = Path('cases/lab08/backup/lab06-teaching-v1/accepted.json'); target = Path('reports/lab08/recovery/restored-collection/accepted.json'); data = source.read_bytes(); digest = sha256(data).hexdigest(); assert digest == '29f066df0d4c68eb9ede9762c215b490f8d2852f48ee89da468fe2e303fa3dfe', 'Backup checksum mismatch'; target.parent.parent.mkdir(parents=True, exist_ok=False); target.parent.mkdir(); target.write_bytes(data); assert target.read_bytes() == data, 'Restored file differs from backup'; print('Restored SHA-256:', digest)"
uv run --locked learning-project lab06 compile-graph --collection reports/lab08/recovery/restored-collection --output reports/lab08/recovery/graph.json
uv run --locked learning-project lab06 verify-graph --collection reports/lab08/recovery/restored-collection --graph reports/lab08/recovery/graph.json
uv run --locked learning-project lab06 query-paths --collection reports/lab08/recovery/restored-collection --graph reports/lab08/recovery/graph.json --start C-RET --max-edges 1 --output reports/lab08/recovery/paths-1.json
```

**Expected result for Student Step 3:** Record three separate observations:

1. **Data restoration:** The first command prints `Restored SHA-256` after checking that the **backup** has the supplied checksum and that the restored bytes match. Open `restored-collection/accepted.json` under `reports/lab08/recovery/` and confirm that `collection_version` is `lab06-teaching-v1`.
2. **Graph rebuild:** The compile command reads the restored collection and writes a new `graph.json`. The verify command reports `Graph verification passed for 3 nodes and 2 edges; source support remains a human judgment.` This checks the graph against the restored collection, not the meaning of the source passages.
3. **Fresh graph query:** In `paths-1.json`, confirm that `start_status` is `present`, `request` specifies an outgoing `requires` query with `max_edges` equal to `1`, and the only path is from **embedding-based retrieval** (`C-RET`) to **query embedding** (`C-QUERY`). Confirm relation record `R-1`, support fragment `F-1`, and qualification `In this teaching route`.

A passing **graph query** demonstrates the tested graph capability after **data restoration**. It does not demonstrate recovery of model-backed answering. Capture `03-graph-recovery.png`.

### Student Step 4 — Check stopping after a controlled model-access failure

Use the first retrieval capture from Student Step 1 only if it shows `candidates returned`. If you have no such capture, record this check as unverified, capture `04-controlled-stop.png` showing why it could not run, and continue to the recommendation. Laboratory 07's `check-boundaries` command runs three controlled diagnostics without contacting a model provider. Use only the **interrupted call** diagnostic for the stopping check in this laboratory. It injects a timeout at the first request for action selection after the captured retrieval; it does not test a real provider outage.

```text
uv run --locked learning-project lab07 check-boundaries --first-action-dir reports/lab08/first-read --output-dir reports/lab08/stop-check
```

In `reports/lab08/stop-check/interrupted/decision-1/`, read `request.json` to identify the task and `provider-response.json` to identify the `TimeoutExpired` event. Link the event to the first action-selection request by citing both files from the same decision directory. Then use `interrupted/run-metadata.json` to check the final status of the attempt. Check that `decision-1` contains no `action.json` or `generation/` and that `interrupted/` contains no `decision-2/`.

**Expected result for Student Step 4:** The partial return was recorded, the attempt ended with `execution failure`, and `task_accomplishment` remained `not judged`. In `reports/lab08/stop-check/summary.json`, look for `honest_stop: passed` and `live_provider_invocations: 0`. The injected call is not a live model invocation. The application did not retry or turn the partial return into a **prerequisite explanation** or a **refusal**. If the command or these checks fail, preserve the available files and report the actual result. Capture `04-controlled-stop.png` whether the check passed, failed, or lacked a usable first retrieval capture.

### Student Step 5 — Recommend whether to continue, change, or restrict local use

As **operator**, declare the intended use: locally explain the prerequisite in the teaching example by retrieving and using the permitted source passages, with no canonical writes and no live users. Evaluate the recorded attempt against the following requirements: operations stayed within the permitted scope; the answer addressed the teaching dependency and explained the role of the **query embedding** in matching vectors; each factual claim in the **generated prerequisite explanation** had a supporting **claim citation** to the **supplied source evidence**. For each requirement, record met, not met, or unverified, with the evidence and reason. A missing record is not evidence that a requirement was met.

As **human evaluator**, use Laboratory 07, Student Step 4, to apply the **Prerequisite explanation check** or **Refusal check** to the actual response. Keep the **evaluator-only judging basis** and judgments outside model requests. Record response quality separately from task accomplishment: a correct **refusal** may pass the **Refusal check** without providing the explanation. If there is no identifiable response, record its absence and do not assign a response-quality judgment. Record available **experiment baseline** resource observations separately; do not treat missing measurements as zero or claim savings from the request inspection.

Recommend continuing the declared local use only if the applicable requirements are met. Recommend a change only if a **configuration comparison** shows a benefit and the **candidate configuration** meets those requirements. Otherwise recommend restricting or stopping the unsupported use and state what must be verified before reconsidering it. State separately what Student Step 3 established about the recovered **graph query**; it cannot justify resuming model-backed answering. The recommendation does not authorize **deployment**.

## Final verification

Fill in `reports/lab08/REPORT.md` in Ukrainian. Keep `complete` only if the required checks ran and produced their required records. Use `honest-partial` when a required result is missing; state which result is missing and why. Do not change runtime records to match the report. Validate the source report and checkpoint inventory before committing:

```text
uv run --locked learning-project lab08 validate-report --report-dir reports/lab08
```

Continue only if validation reports `status: passed`. If validation fails, correct the report or restore the missing checkpoint evidence and run validation again. An `honest-partial` report must pass validation too.

Commit the source report, the first four screenshots and the available evidence under `reports/lab08/` to your personal branch. Do not commit the generated verification report, the final verification screenshot or the Teams copy. Verify the exact final commit from PowerShell:

```powershell
$finalCommit = git rev-parse HEAD
uv run --locked learning-project lab08 verify --report-dir reports/lab08 --final-commit $finalCommit
```

Or from a Linux/macOS shell:

```bash
final_commit=$(git rev-parse HEAD)
uv run --locked learning-project lab08 verify --report-dir reports/lab08 --final-commit "$final_commit"
```

Continue to packaging only if verification reports `outcome: passed` for the exact current HEAD, including for an `honest-partial` report. If verification fails, inspect the failed checks. Correct the report or file inventory without rewriting runtime evidence, validate again, commit any corrections, and verify the resulting HEAD. Do not submit a failed verification as a passing result.

A passing result checks the submitted file inventory and its binding to the current Git commit. It does not certify answer quality or the recommendation. Capture the actual verification output as `05-final-verification.png`. Do not edit the committed report to insert the hash. Prepare the Teams copy after capturing the last screenshot:

```text
uv run --locked learning-project prepare-report reports/lab08/REPORT.md
```

### GitHub branch check before submission

Before submitting in Teams, push the verified commit on your personal branch to your fork. Replace `STUDENT-ID` with your identifier. Run the commands in order. The first two must show your fork as `origin` for fetch and push and `lab08/STUDENT-ID` as the current branch.

```text
git remote -v
git branch --show-current
git push -u origin HEAD
git ls-remote --exit-code origin refs/heads/lab08/STUDENT-ID
```

The last command must return the full final commit hash recorded by verification. If the branch is missing, a command fails, or the hashes differ, resolve the discrepancy before submitting. Do not force-push.

## Submission artifacts

Follow the [Laboratory standing rules](../../LABORATORY_STANDING_RULES.md). Attach these files individually to the Laboratory 08 assignment in Microsoft Teams:

- `reports/lab08/submission/REPORT.md` — the generated Ukrainian report with embedded screenshots.
- `reports/lab08/verification-report.json` — the actual verification result and full commit hash.

## Control questions

- Which record distinguishes an unsuccessful stop from a **refusal**?
- Which repeated values were **supplied source evidence**, and which belonged to an operation result?
- What does the fresh **graph query** verify, and what remains unverified about model-backed answering?
- Which observations support the recommendation for the declared local use?

## Optional extension

None.
