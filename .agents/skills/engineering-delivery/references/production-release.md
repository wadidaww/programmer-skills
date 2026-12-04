# Delivering software for release

Use this workflow when asked to ship a production application, commercial website, enterprise feature or installable tool. Own the implementation, tests and release decision. Scale the depth to what users, operators and buyers actually depend on.

## Define the release before building

Trace the first customer journey from discovery or install through the useful result, including setup, identity and recovery. Identify the buyer, operator, roles, data boundaries, supported platforms, target deployment and existing service commitments. Read the product brief, contracts, repo and CI. Derive acceptance checks with observable outcomes. Infer reversible details and document them. Escalate product commitments only when a different answer changes what can ship. Keep implementing independent work.

Make a short release record in the existing task or PR. List scope, target environment, revision or artifact digest, evidence for each material requirement, and unresolved blockers. A local demonstration, a staging-qualified artifact and a live verified rollout are distinct milestones. Claim only the one exercised.

## Choose and prove the stack

Prefer the repository's supported stack and mature framework primitives. For greenfield work choose a maintained stack for the runtime, team and operating environment. Verify one decisive integration by exercising the installed version. Use framework-supported identity, migrations, validation, accessibility primitives and packaging. Evaluate third-party maintenance, license, support window and recurring costs for material dependencies. Keep a dependency lock and reproducible clean build. Choose the simplest architecture that meets the service contract.

## Deliver across the boundaries that matter

| If the product depends on | Implement and exercise |
| --- | --- |
| Web or mobile UI | Follow a new user through onboarding to their outcome and recovery. Exercise loading, empty, error and success states as applicable. Check a narrow and wide viewport, keyboard operation, visible focus, useful labels and readable errors. Use a real browser against the actual server. Validate accessibility against the promised target, including manual checks that automation misses. |
| APIs, background jobs, integrations | Verify schema and compatibility, access control, timeouts, cancellation, retry semantics and idempotency where applicable. Use an authorized provider sandbox for external contract claims. Failures must be diagnosable and retries must preserve data. |
| Persistent data and identity | Enforce ownership and roles on the server, including tenant boundaries. Use framework sessions and request protection. Exercise two ordinary accounts, a relevant privileged workflow, old data and safe migration. Verify backup and restore from disposable copies. Establish storage, deletion and retention obligations. |
| Enterprise buyers | Derive applicable identity, provisioning, audit/export, isolation, availability, accessibility, privacy and support obligations from the deal or product brief. Trace each required control to its owner and evidence. SSO, SCIM, data residency and review by counsel depend on actual commitments. |
| Paid accounts or distribution | Exercise entitlement changes, cancellations, duplicate events, upgrade/downgrade and recovery if sold that way. For distributed tools, install the built artifact into a clean supported environment and exercise first-use, upgrade, configuration, exit codes and uninstall. Confirm distribution rights, notices, signing and update channels when applicable. |
| Operated services | Ship a production entry point, validated configuration and secrets handling, readiness, structured failure signals and a support path. Set measurable latency, throughput and recovery targets from actual needs. Test representative traffic and bottlenecks. Verify the target platform's resource limits, monitoring, paging, backup and restore. |

## Verify and revise the actual release candidate

Use the established CI/test framework. Turn release-critical claims into executable gates wherever possible. Build once, identify the artifact and run the intended runtime from clean dependencies. Drive a real user journey end to end with persisted state. Run a relevant failure, restart, upgrade or rollback and examine the resulting state. Review the diff, the rendered interface and operational experience. Fix material findings, rerun failed cases and run the full relevant suite on the final revision. Keep external acceptance checks separate from implementation where practical. Protect production data throughout.

Challenge data growth separately from a one-record happy path. For histories, searches, exports and queues, seed a realistically large account or dataset. Measure the first response or bounded work unit, memory or bytes where relevant, and verify that older items remain accessible. Prefer the framework's pagination, streaming or batching primitives. Use the actual service budget or label an illustrative test profile explicitly.

For each release-critical item record passed, failed, unverified, or inapplicable with a reason. Each pass names a command or observation, environment, revision and result. Missing prerequisites, skipped required tests, a broken critical path, or an unverified commercial commitment keep the affected release blocked. Continue useful work. Identify what evidence would clear each blocker and the accountable owner if known.

## Roll out and operate

For an authorized rollout use staged exposure suited to the product, compatible migrations and explicit stop signals. Establish rollback or forward recovery, consider writes made after rollout, and rehearse recovery on disposable state. Verify the deployed version through its public path, monitor the relevant user and service indicators, and record the release disposition. When deployment is outside the task, deliver the tested artifact, commands, rollout/rollback instructions and outstanding environment checks. Never infer launch authorization from a readiness request.

[Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) · [WCAG overview](https://www.w3.org/WAI/standards-guidelines/wcag/) · [Google SRE canary releases](https://sre.google/workbook/canarying-releases/)
