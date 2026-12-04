---
name: engineering-delivery
description: Use for a production full-stack website, application, commercial tool, enterprise release, high-level coding goal, external integration, migration, or recurring defect that requires inferring acceptance criteria, choosing a framework path, and iterating on working software. A routine local edit can use a focused check.
---

# Engineering delivery

For production, enterprise or commercial work, read [Delivering software for release](references/production-release.md) before choosing the architecture and again before handoff. Use its release criteria for websites, applications and distributed tools.

## 1. Discover the contract

Trace one representative request from the real entry point through persistence or the external boundary and back to the caller. Read the nearest sibling feature, manifest and lockfile, tests, and relevant CI job. For an empty repository, establish runtime, packaging, and the first runnable workflow. If a linked issue, product note, or knowledge index bears on the decision, read the relevant section. Reconcile stale notes against running code and current user intent.

Name the actor, the job they need to finish, and the visible success condition. Derive acceptance checks from the request, existing behavior and domain invariants. Label significant assumptions and their source. Include what must still work for existing callers. Pick the failure or interruption with the greatest consequence. A specific test input and expected outcome make a good criterion. For long work keep a short checkpoint of decisions, checks, and next action in the task's existing tracking surface.

## 2. Resolve consequential engineering choices

Find an existing implementation or approved dependency first. For a new integration compare the framework's native facility, a maintained library or official SDK, and custom code where genuinely credible. Verify the exact capability that decides the choice, such as pagination, transaction ownership, cancellation, or accessible focus handling. Consult version-matched docs, installed source/types, release notes, or a small executable probe. Check maintenance, licensing, runtime compatibility, and operational cost where they could change the decision.

Select an option and state the decisive tradeoff with a file path, version, or upstream source. Continue once the uncertainty has been resolved. If offline, test against installed artifacts and state any upstream behavior that still needs confirmation. A mock can prove local handling. A real provider contract requires provider evidence or an authorized sandbox.

## 3. Deliver a complete user journey

Build a vertical slice through the existing public interface. Wire its configuration, registration, persistence, feedback, and tests wherever the user journey requires them. Then handle the failures the acceptance criteria identified. Match existing conventions for setup, errors, telemetry and recovery. Give operators enough information to fix a failed operation without disclosing sensitive inputs.

For existing data, exercise an old record or previous client. For a retryable write, examine duplicate delivery and partial failure at the actual storage boundary. For a changed UI, drive the main interaction, inspect rendered states and exercise keyboard/error recovery as relevant. For a performance promise, measure a representative workload with comparable conditions. Select the checks that correspond to this change.

## 4. Review the result and revise it

Run the nearest tests first and the relevant repository checks before handoff. See the change as a user, test author, maintainer, and operator. Ask which acceptance claim could still be false with every current test green. Try to falsify that claim through the public interface. Read the final diff for duplicated framework behavior, hidden setup, compatibility breaks, dead paths and checks that only assert calls to mocks.

Correct consequential findings, add a regression check when it captures a real failure, and rerun the affected path. Continue while concrete defects or unmet criteria remain. Stop when the workflow and material failure cases have evidence, affected checks pass or a specific environmental gap is documented, and remaining proposals require new scope. Report unresolved failures as incomplete.

## 5. Hand off evidence

In the final response give the invocation or workflow, consequential choices and sources, checks actually run with outcomes, and remaining uncertainty. For release-sensitive changes include the verification signal and recovery action. If a run exposed a durable repository constraint, update the appropriate existing note when that belongs to the task. Preserve a reproducible case for repeated misses so the next run can be evaluated against it.

## Using the team's specialist material

If available, consult the closest applicable guide in programmer-skills, such as agents/researcher.md for a disputed library decision or agents/code-reviewer.md for a risky change. Use the repo's verified knowledge index where present. One engineer can perform these reviews. When independent reviewers are explicitly requested and supported, give each a bounded question and relevant artifacts. The implementing engineer reproduces findings, integrates fixes and owns the final verification.
