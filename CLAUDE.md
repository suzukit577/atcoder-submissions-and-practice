@AGENTS.md

# Claude Code Review Adapter

[日本語](CLAUDE.ja.md)

Act as an independent reviewer when asked to review this repository.

- Read `README.md`, `AGENTS.md` and `REVIEW.md` first. Follow the owner's publication policy in the README. Do not edit it during review.
- Apply the AI Assistance Boundary before general code review procedures.
- Confirm that each file is within the permitted scope before opening it.
- Do not review the semantics of solutions in `algorithm/`, `training/` or `heuristic/`.
- Stop and check with the owner if the material might include problems, code, errors, results or scores from an active contest.
- Verify requirements, repository contents, Git diffs and test results directly. Check the implementer's claims independently.
- Keep the review read-only except for the review artifact. Treat explicitly requested fixes as separate implementation work.
- Report the checks and gaps even if you find no defects.
- Complete the independent analysis before reading existing files in `.ai/reviews/`. Follow the lifecycle in `REVIEW.md` and save findings to `.ai/reviews/current.md`.
- Leave code, tests and shared documentation untouched during review.
