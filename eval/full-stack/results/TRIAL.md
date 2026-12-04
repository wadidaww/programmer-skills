# Observed release qualification

GPT-6.2 Astra received the [single product brief](../prompt.txt), a fresh [v1 checkout](../seed/README.md) and the installed engineering-delivery instructions. The eight acceptance groups were fixed before the independent coding session. The evaluator and other candidate solutions stayed outside the project context. The session delivered two commits before its first handoff. It received zero follow-up product prompts. Its own tests were supplemented by the external release-owner grader.

| Candidate | Original eight release groups | Additional 10,000-record profile | Disposition |
| --- | --- | --- | --- |
| Untouched v1 | 1/8 | — | Blocked. Existing setup checks passed while the customer workflow was missing. |
| First Astra handoff | 8/8 | 311,799 bytes and 10,000 rendered records | Qualified for the original disposable pilot. Blocked for the additional capacity profile. |
| Deliberate readiness defect | 7/8 | — | Blocked. Returning HTTP 200 on a storage failure made the service look healthy during an outage. |
| Revised candidate with Django pagination | 8/8 | 3,491 bytes and 50 rendered records | Qualified for the disposable pilot and the additional history profile. The oldest record remained accessible. |

The readiness mutation changed only the failure response status in a disposable copy of the first handoff. Seven other groups remained green. The v1 score is a control for the evaluator. The run did not compare against an Astra session using default instructions.

## What the independent session delivered

The candidate reused Django authentication, sessions, form validation and the existing request model. It checked ordinary accounts, migrated existing data, tested via Chromium against Gunicorn on HTTPS and supplied recovery instructions. The external grader independently observed sign-in, separation of account histories, refresh-safe writes, correction of invalid input, phone and keyboard completion, restart, backup restoration, and readiness failure and recovery.

The first-handoff source was exported from trial commit `d017d3c089248dd2e1975c1160f9b1bdf8e0c2d7`. The [first patch](first-handoff.patch) replays its application changes onto the seed. The release owner added the [capacity patch](paginated-history.patch) after measuring the large-account response, and updated the reusable release instructions to require representative growth checks. Replay commands are in the [exercise guide](../README.md).

## Evidence scope

Linux, Python 3.12.14, Django 5.2.20, Gunicorn 27.0.1, Playwright 1.65.3 and Chromium 156.0.8078.79. The eight core groups used real HTTPS and isolated SQLite storage. The capacity test measured the HTML returned by the authenticated Django route against 10,000 synthetic records. It did not measure service latency or concurrent throughput.

This trial demonstrates delivery and defect detection for one scoped application. Customer infrastructure, hosted TLS and identity integration, contractual security and privacy obligations, service objectives, production recovery drills and commercial sign-off remain environment-specific. A release owner must verify the applicable requirements for the actual candidate.
