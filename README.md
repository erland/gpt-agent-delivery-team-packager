# Agent Delivery Team Packager

Create and update project-root-ready agent delivery team ZIP packages, with Codex-first roles, OpenCode-compatible guidance, validation and ChatGPT ZIP workflows.

Project version: **1.1.0**. Build engine: **GPT Byggaren 1.7.1**, canonical installed files committed with the source.

## Build and validate

Requires Python 3.11+ with PyYAML and jsonschema.

```bash
python -m pip install PyYAML jsonschema
python -B scripts/lint_gpt_project.py --project-root .
python -B scripts/test_delivery_templates.py
python -B scripts/build_distributions.py --project-root . --version "$(cat VERSION)"
python -B scripts/validate_distributions.py --project-root .
python -B scripts/validate_generated_delivery.py --project-root . --require-current-targets --project-zip "dist/agent-delivery-team-packager-project-$(cat VERSION).zip" --dist-dir dist
```

Outputs: project ZIP and Chat, OpenAI Plugin, Claude Project, Claude Skills, Claude Plugin and OpenCode ZIPs, checksums and delivery manifest. The historical Custom GPT output is retired.

The `templates/` and `fixtures/` directories preserve the project delivery-team content. The generated package scripts belong to the target repository, not a separate assistant Engine. See [migration notes](docs/migration-notes.md) and [status](STATUS.md). GitHub Actions uses VERSION for CI and the published release tag for releases.
