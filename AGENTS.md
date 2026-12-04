## Delivering engineering changes

For a broad feature, integration, migration, or recurring defect, use the engineering-delivery skill in .agents/skills/engineering-delivery/SKILL.md. Take ownership from discovery through verification. A narrow, well-understood edit can go directly to implementation and a focused check.

Start from the user's workflow and this repository's existing contracts. Derive observable acceptance criteria, choose reversible implementation details, and carry the work forward. Ask when different answers would materially change a product promise, external commitment, cost, or irreversible operation. Follow applicable repository conventions and the user's scope.

For an integration, find the closest working example and the installed framework's supported extension point. For a material choice, verify the relevant API against the installed version or upstream documentation and exercise a representative call. Explain a custom implementation when it creates ongoing maintenance work.

Before handoff, exercise the normal entry point, challenge the result with the most consequential plausible failure, fix the defects you find, and rerun affected checks. Report what a user can now do, the evidence, and any important gap. Keep optional ideas separate from the requested work.

For a production, enterprise, or commercial release, use the engineering-delivery skill and its references/production-release.md workflow. Build the full user journey and report a release disposition tied to the tested revision and environment. A missing critical check keeps the affected release blocked.
