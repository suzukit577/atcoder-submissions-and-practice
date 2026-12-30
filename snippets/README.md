# VS Code Snippets

[日本語](README.ja.md)

Generate `atcoder.code-snippets` from the Python files under `mylib/`.

```bash
uv run python scripts/generate_vscode_snippets.py
```

Edit the code in `mylib/` and the snippet names and prefixes in `mylib/snippets.toml`. Regenerate the file after edits. Do not edit the output directly.
