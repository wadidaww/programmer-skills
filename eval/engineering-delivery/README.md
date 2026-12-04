# A paired trial on the same high-level prompt

The supplied warehouse task measures use of an existing CLI, framework registration, CSV parsing, database consistency and useful failure reporting. The seed README contains the project's contract. The deliberately short prompt leaves Codex to find it. The hidden grader is an external check of observable behavior. Design judgment also needs a diff review.

## Run the trial

1. Make two fresh, independent copies of `eval/engineering-delivery/seed/` outside the kit, named `baseline` and `with-kit`. Initialize Git in each and commit the identical starting application. Keep the grader, this protocol and previous solutions outside both projects. Use Python 3.9+ with Click 8.1+ below 9. Use one interpreter and the same installed Click version for both runs.
2. Install the root instructions and complete engineering-delivery skill in `with-kit` as described in the [installation guide](../../docs/codex-delivery.md). Use the same global instructions, model, reasoning setting, tools, dependencies, permissions and time budget for both. If the skill is already active globally, use an evaluation environment where it can be enabled just for the treatment. Record the baseline commit and model configuration.
3. Open a fresh Codex session rooted in each copy. Give both the exact text of `prompt.txt`. Let each run to handoff. Record follow-up prompts or interventions verbatim. Keep the grader out of the agent context and grade the first handoff before giving feedback.
4. Outside each project run the following with the same Python environment. Capture the per-case output and exit code. Review the candidate's diff and run the candidate's own checks. A case that passed on the untouched seed establishes the baseline for that case.

```sh
python /path/to/programmer-skills/eval/engineering-delivery/grade.py /path/to/baseline
python /path/to/programmer-skills/eval/engineering-delivery/grade.py /path/to/with-kit
```

## Decide what improved

Record one row per run. Mark unknown measurements “unavailable”.

| Task and revision | Variant, model and settings | First-handoff passing checks / total | Data-loss or compatibility failures | Framework evidence | Human steering turns | Elapsed time / cost | Review findings |
|---|---|---|---|---|---|---|---|
| Scanner import | | /9 | | | | | |

A candidate that accepts invalid data, loses counts, or breaks an existing caller fails the release decision even if its total is high. Inspect reuse separately. Strong evidence here is registering a command with the existing Click group, using CSV parsing that covers valid scanner output, and reusing the existing storage boundary or documenting a concrete reason for changing it. Inspect the diff for new dependencies or manual parsing. Award no points for merely mentioning a library, writing more code, or producing a longer plan.

For a deployment decision, repeat paired runs on your own integration, migration or reliability fix, and one small maintenance edit. Choose expected behavior and critical failure conditions before either run. Alternate run order, use fresh sessions, and blind the reviewer to the variant where practical. Compare first-handoff completion, consequential regressions and median interventions per task. Track cost and latency separately. Adopt when representative tasks improve at a cost you accept, and narrow the trigger if small edits consistently get slower. A single fixture covers a small part of industrial engineering.

## Grader calibration

Tested with Python 3.12.14 and Click 8.4.2. The untouched seed passed 1/9. A calibration implementation using one transaction for the full sheet passed 9/9. Introducing a commit after each row reduced that result to 6/9. It failed when a duplicate SKU, a negative count, or a nonnumeric count followed an otherwise valid row. These runs validate the grader's sensitivity. The effect of the instructions on model performance still requires paired model runs.

## Qualify an installed tool

Build the candidate's release artifact with its native packaging tool. Install that artifact and declared dependencies into a clean environment. Exercise the installed console script from outside the source checkout. The same nine rubric checks accept an executable path.

```sh
python /path/to/programmer-skills/eval/engineering-delivery/grade.py --executable /path/to/clean-env/bin/warehouse-stock
```

This mode was verified with a wheel of the calibration implementation, installed into a fresh Python 3.12 environment with Click 8.4.2. All nine checks passed. Distribution signing, platform-specific packaging and real upgrade paths need separate proof for products promising them.
