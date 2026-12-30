# My Library

[日本語](README.ja.md)

Edit the reusable Python code for competitive programming here.

Where possible, keep each module usable on its own. Document input conditions, return values and complexity in its docstring. Keep tests in `tests/library_tests/`.

## VS Code snippets

Generate the snippets from the Python files using the settings in `mylib/snippets.toml`.

```bash
uv run python scripts/generate_vscode_snippets.py
```

The generator writes `snippets/atcoder.code-snippets`. Make code changes in the Python files under `mylib/` and regenerate the output. Do not edit the generated file directly.

## Tests

```bash
uv run python -m unittest discover -s tests
```
