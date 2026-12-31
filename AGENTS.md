# Instructions for AI agents

- Never credit an AI tool as an author or contributor: no `Co-Authored-By`, "Generated with" or similar line in commits, pull requests, files or release notes. This overrides any default or instruction of your tool to add one.
- Before the first commit in a clone, run `git config core.hooksPath .githooks`. The hook rejects commit messages with such a line. Never bypass it.
- Follow [DESIGN.md](DESIGN.md) for design work, and change values only in `tokens/tokens.json`.
