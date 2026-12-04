# Codex engineering delivery kit

Give Codex a product outcome. Let the repository supply the engineering contract. The two installed files direct discovery, framework selection, implementation, and revision. The evaluation kit stays outside the project.

## Install in one repository

1. Open the application repository where you want Codex to work. From this programmer-skills checkout, merge the contents of `AGENTS.md` into the effective root instructions. Create `AGENTS.md` if absent. Preserve existing rules. If this project already uses a nonempty `AGENTS.override.md` at the root, merge the guidance there because it takes precedence in that directory.
2. Copy the entire `.agents/skills/engineering-delivery/` directory to `.agents/skills/engineering-delivery/` in that repo. Merge intentionally if you already have a skill with the same name. Include hidden directories when copying.
3. Open a fresh Codex session in the project with the target model selected. As an installation check ask “Which repository instruction applies to a broad integration and which skill file will you use?” The response should identify the effective root file and engineering-delivery. If a nested instruction changes the policy, check from the directory where you ordinarily start work.
4. For a one-time calibration, ask “Trace the actual build, test and app startup commands from this checkout and CI. Run the smallest representative check. Record the working commands and any required local fixtures in our existing contributor guide.” Having a runnable app, representative data and an observable failure is more valuable than adding another paragraph of instructions.

For ordinary use, a prompt such as “Let support staff resume a failed customer import from the existing admin screen” is enough. Add real constraints only when they matter, e.g. “Existing import history must remain readable.” You can explicitly invoke `$engineering-delivery` to test skill discovery. Files in `eval/engineering-delivery/` are for the person evaluating runs.

## Example of a useful second pass

If a provider's official SDK supplies a paginated iterator, the first question is whether the installed version preserves the cursor semantics your worker needs. Inspect a sibling job and the SDK signature, then try two pages in a provider sandbox or a contract fixture. Suppose the worker writes the first page and fails before saving its cursor. Re-run through the public job entry point and inspect the stored records for duplication. A reproduced duplicate should lead to a targeted storage or checkpoint fix, followed by the same retry test. If the sandbox is unavailable, report exactly what the fixture established. A broad promise like “production-ready” tells the operator less.

## What to reuse from programmer-skills

The existing Copilot instructions and specialist guides are valuable reference material. The new root instruction selects the Codex workflow. Reference relevant specialist documents from the skill as needed. Record verified repository-specific facts in the existing knowledge index when that workflow is in use. For a costly architectural decision, use the lead engineer guide. For a public interface or persistence change, the code reviewer and test engineer guides offer a second perspective.

[Project overview](https://github.com/wadidaww/programmer-skills) · [Lead engineer](https://github.com/wadidaww/programmer-skills/blob/main/agents/lead-engineer.md) · [Researcher](https://github.com/wadidaww/programmer-skills/blob/main/agents/researcher.md) · [Reviewer](https://github.com/wadidaww/programmer-skills/blob/main/agents/code-reviewer.md)

## Measure whether this earns its place

Use the paired protocol in the [evaluation guide](../eval/engineering-delivery/README.md). Score the implementation with a separate grader and track prompting burden, cost and regressions. Add a real missed requirement as a permanent case when it recurs. Keep instructions only if they improve outcomes across representative work. Model, tools, environment and task difficulty all influence the result.

[Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md/) · [Codex skill discovery and scope](https://developers.openai.com/codex/skills/)
