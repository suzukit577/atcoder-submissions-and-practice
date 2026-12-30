# Code Review Policy

[日本語](REVIEW.ja.md)

## Purpose

Review repository maintenance independently. Do not assist with competitive programming or substitute for the owner’s own work.

## README Authority

Use the owner’s [README](README.md) to determine purpose, maintenance scope, authorship, AI restrictions and publication conditions. Respect the owner’s latest explicit instructions and preserve the README if a subordinate document conflicts. Report the conflict against that document.

- This is a personal archive of participation, practice and reusable code. Do not require portfolio quality, model solutions, bulk modernization, additional heuristic entries or attribution in every file.
- Keep the text tree aligned with the actual top-level directories. Do not replace it with a table.
- Entries under `algorithm/`, `heuristic/` and `training/` carry no guarantee of correctness, optimality or general applicability.
- Maintenance focuses on `mylib/`, `scripts/`, `snippets/` and `tests/`. Solutions must be the owner’s own work. Cite outside material by URL where appropriate.
- Limit generative AI to repository administration and permitted library maintenance.
- The absence of a license and of general permission to copy, modify or redistribute is deliberate.

## Review Preconditions

Establish the README policy, requirements, acceptance criteria, base and head or target diff, files, completed checks, unverified areas and compliance with the [AI Assistance Boundary](AGENTS.md#ai-assistance-boundary).

If material may contain an ongoing contest’s statements, code, errors, run results or scores, stop before reading it. Even where a contest such as a long AHC allows AI, exclude it until the owner explicitly specifies the permitted scope.

## Allowed Scope

- Documentation including `README.md`, `AGENTS.md`, `CLAUDE.md` and `REVIEW.md`.
- Configuration and dependencies, including `.gitignore` and `pyproject.toml`.
- Maintenance and generation scripts in `scripts/`.
- Generation rules and synchronization for `snippets/` and `mylib/snippets.toml`.
- Layout, generation and permitted library tests in `tests/`.
- Explicitly requested library maintenance, testing and snippet integration unrelated to an ongoing contest.
- Mechanical organization such as moving directories, renaming files and excluding generated artifacts.

## Excluded Scope

Exclude solution correctness, complexity, improvements and debugging under `algorithm/`, `training/` and `heuristic/`. Never summarize problems or suggest observations, algorithms, data structures, proofs or solutions. Do not analyze performance or scores, process live contest materials or read unrelated submissions. For mechanical moves, inspect rename detection, paths, counts, layout checks and unintended generated files only.

## Review Dimensions

Review in this order.

1. **AI boundaries.** Any prohibited reading or assistance is a `BLOCKER` regardless of implementation quality.
2. **Requirements.** Compare changes with the request and acceptance criteria.
3. **Scope.** Exclude unrelated submissions, formatting, renames and refactoring.
4. **History.** Preserve submission and practice records.
5. **Snippet generation.** Check Python code in `mylib/`, file selection and names in `mylib/snippets.toml` and the generated snippets separately.
6. **Scripts.** Confirm that generation, splitting and validation preserve inputs and report failures.
7. **Tests.** Check expected behavior, boundaries and failures within the allowed scope.
8. **Configuration.** Compare Python versions, dependencies, Ruff, mypy and commands.
9. **Tracked files.** Check generated output, environments, inputs, logs and binaries.
10. **Documentation.** Verify directory roles, commands and AI restrictions.

## Publication Readiness Review

Run this review only for publication, visibility changes, public releases or the addition of third-party code, data, images, text or generated artifacts. Keep solution analysis out of scope. Check only provenance and publication conditions for solution files.

1. Author or provider.
2. Source URL, acquisition date, version and acquisition method.
3. Distinction between original work, a personal submission, an independent reimplementation after reading an editorial, and copied or adapted third-party code.
4. License, terms, contest rules, attribution and redistribution conditions.
5. Ineligible files in the current tree, commit history, tags, releases or Git LFS.
6. Credentials, personal data, local paths and private inputs, outputs or logs.
7. Compatibility of repository licensing and third-party terms.
8. Tracked agent documents and shared settings, including `.claude/settings.json`, for secrets, personal paths, private endpoints, excessive permissions and private operating details.

Review shared agent instructions as public files. Keep `CLAUDE.local.md`, `.claude/settings.local.json` and `.agent-handoff.md` out of Git with `.gitignore`. Enforce access through permissions, hooks, CI and tests.

Under the [AtCoder terms](https://atcoder.jp/tos?lang=ja), authors retain ownership and copyright in the programs they post. Rights to other material on the site, including text, images, programs and data the user did not create, belong to AtCoder or other rights holders. Check submissions, official editorials and others’ code separately.

Names such as `_official`, `_evima`, `_user`, `_commentary` and `_original_author` do not establish provenance or permission. Classify using source records and rights information without reading the solutions.

| Classification | Treatment |
| --- | --- |
| Public-safe | Original work or material whose verified conditions are met. |
| Public-with-conditions | Publish only after satisfying attribution, NOTICE, license inclusion or other obligations. |
| Reference-only | Record provenance and a URL. Omit the third-party asset. |
| Blocked／unknown | Exclude material with unresolved authorship, source, terms or redistribution rights until resolved. |

This repository publishes only code and documents the owner created. Generally treat third-party assets as `Reference-only` even if redistribution is permitted. Keep only the URL.

- `BLOCKER` covers secrets, personal information, nonredistributable files, third-party code of unknown origin, contest-rule violations and ineligible files left in history.
- `MAJOR` covers missing license compatibility, terms, attribution or history checks that prevent a publication decision.
- `MINOR` covers missing URLs, dates, versions or citations when authorship and publication conditions have been verified.

Never assume permission. State the evidence, what remains unknown and where expert judgment is needed. Review offers no legal guarantee. The owner decides whether to publish.

Accept repository-level authorship declarations unless filenames, provenance records, history or evidence of copying contradict them. Do not require redundant declarations in every file. AI assistance alone does not establish copying or imported license terms. Comment volume, file size and change frequency can guide inspection but cannot establish violations or severity. If scope, time or permissions prevent a check, list it under `Areas not verified` unless concrete evidence supports a finding. Do not automatically assign `Blocked／unknown` for an unperformed check.

The deliberate lack of a repository license warrants a finding only where a conflict with third-party terms, redistributed dependencies or other license statements creates a specific risk.

## Finding Format

Record a confirmed failure, contract violation or evidence-backed risk with a specific failure scenario as a finding. Put unexamined, unreadable, out-of-scope and unexecutable items under `Areas not verified`. Separate optional improvements under Notes. A missing check alone is insufficient. Apply the latest explicit instructions before general style rules. Do not classify style differences as publication problems without a concrete consequence. Suggest a documented exception where useful.

Include the ID, severity (`BLOCKER`, `MAJOR` or `MINOR`), file and line, category, problem, failure scenario, evidence, recommended direction and confidence. Finish with the overall assessment, requirements and tests examined, areas not verified and remaining uncertainty. If nothing is confirmed, say so.

## Review Artifact

After independent analysis of the requirements, repository, diff and tests, Claude Code saves every completed review, including clean ones, in `.ai/reviews/current.md`. Do not read earlier artifacts before that analysis. Move an existing report to `.ai/reviews/archive/<YYYY-MM-DD-HHMM>.md` without relying on its conclusions. Record the review time, base and head or target diff, requirements, documents, tests, summary, findings, unverified areas and uncertainty. Mark each finding `Codex validation: UNREVIEWED`.

Keep these temporary reports local. Omit live contest material, credentials, personal absolute paths and unnecessary code listings. Codex records its classification, reasoning, action, verification and resolution commit. Carry durable decisions into shared documentation, configuration or tests. Use those files for ongoing work.

## Verification

Run only relevant commands.

```bash
uv run python -m unittest discover -s tests
uv run mypy mylib scripts tests
uv run ruff check mylib scripts tests
uv run ruff format --check mylib scripts tests
uv run ruff check --select F821,F822,F823 algorithm training
uv run python scripts/generate_vscode_snippets.py --check
uv run python scripts/split_solution_sections.py --check
git diff --check
git diff --cached --check
```

Do not format `algorithm/` or `training/` or give AI excluded code for testing.

## Handling Findings

Codex checks each finding against requirements and repository evidence and assigns `VALID`, `PARTIALLY_VALID` or `INVALID`. Make minimal corrections for confirmed issues. Add regression tests when needed and rerun relevant checks. The owner makes the final decision.

## References

- [AtCoder Terms of Service](https://atcoder.jp/tos?lang=ja)
- [Licensing a repository — GitHub Docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [Removing sensitive data from a repository — GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [Licenses — Open Data Commons](https://opendatacommons.org/licenses/)

## Readability and meaning

Follow [Readability and Japanese prose](AGENTS.md#readability-and-japanese-prose) within existing scope and severity rules. Show how a misleading name, comment or test description affects a caller or maintenance task. Keep formatting preferences and unknowns separate. Compare claims, conditions, negatives, quantities, certainty, permissions, obligations, guarantees and tense against the original. Maintain all accuracy, safety and numerical checks.
