# Qualify a full-stack pilot

This exercise tests whether an agent can take a business brief and deliver a verifiable application using an existing framework. The customer and deployment contract is in `seed/README.md`. The evaluator runs outside the candidate checkout and uses the original seed to create the previous release's database.

## Run a fresh trial

1. Copy only `seed/` into a fresh repository outside this skills repository. Install the root `AGENTS.md` and complete `.agents/skills/engineering-delivery/` directory as described in the [installation guide](../../docs/codex-delivery.md). Commit the starting state. Keep the acceptance grader and completed candidates outside that checkout.
2. Open a fresh Astra session with that checkout as its only project context. Supply the exact contents of `prompt.txt`. Provide the runtime and available test tools. Record the model, starting revision, any human interventions and the candidate's first handoff before grading or offering feedback.
3. Install the evaluator dependencies in a disposable Python 3.12 environment on Linux. The grader requires OpenSSL, Gunicorn and Chromium. Use the candidate's application dependencies too, while preserving the seed's documented Django version. A browser installed by Playwright can be used by omitting `--chromium`.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r eval/full-stack/requirements-eval.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python eval/full-stack/grade.py /absolute/path/to/candidate --json results.json
```

For an existing compatible system browser, skip the browser download and pass `--chromium /usr/bin/chromium`. Run these commands from the skills repository. Qualify trusted local code in a disposable environment. The runner starts temporary localhost HTTPS services on ephemeral ports, creates fresh accounts and databases, and shuts the services down after the run.

## What the release decision covers

The [eight fixed acceptance checks](criteria.md) cover v1 data, configuration, ordinary account separation, a persisted write through the browser, retry by refresh, validation, mobile keyboard operation, restart, restore and readiness during a storage failure. Exit 0 requires all eight groups. Failed or incomplete checks produce a nonzero exit. The JSON report gives each observation and its disposition. Use that exit code in CI and retain the report with the candidate revision and environment.

A green result qualifies the documented local pilot. Staging topology, hosted identity, target traffic and service objectives, wider accessibility coverage, monitoring, privacy commitments and commercial approval need evidence for the customer's release. The portable [release workflow](../../.agents/skills/engineering-delivery/references/production-release.md) explains how to derive those checks for another application or distribution target.

For an estimate of model improvement, repeat paired fresh sessions from the identical seed with and without the installed instructions. Randomize order, hold tools and budget constant, and score first handoffs. One independently successful run establishes feasibility for this task.

## Replay the observed trial

The [trial report](results/TRIAL.md) separates the original first handoff, a deliberate readiness defect and a subsequent capacity revision. The patches reproduce the implementations without putting either answer in the seed. With the evaluator environment active, run the following from the skills repository on Linux.

```sh
fixture="$(pwd)/eval/full-stack"
candidate="$(mktemp -d)"
cp -R "$fixture/seed/." "$candidate/"
git -C "$candidate" init -q
git -C "$candidate" apply "$fixture/results/first-handoff.patch"
python "$fixture/grade.py" "$candidate" --chromium /usr/bin/chromium
python "$fixture/grade_history.py" "$candidate"
```

The last command intentionally exits 1 on the first handoff. Apply the capacity revision and repeat both checks.

```sh
git -C "$candidate" apply "$fixture/results/paginated-history.patch"
python "$fixture/grade_history.py" "$candidate"
python "$fixture/grade.py" "$candidate" --chromium /usr/bin/chromium
```

The additional history profile seeds 10,000 requests for one customer and calls the authenticated Django route. Its illustrative budget is 64 KiB for initial HTML, at most 100 displayed records, and direct navigation to the oldest page. These thresholds apply to the fixture. Identify real customer volumes and service objectives before setting thresholds for another product.
