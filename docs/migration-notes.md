# Migration notes

Source: main at 472e8e7, version 1.0.0. The automatic inventory had no profile and incorrectly identified the payload AGENTS.md as an assistant instruction; manual review identified gpt-configuration/instructions.txt as authoritative. All original behavior is retained in canonical/instructions.md, plus portable execution guidance. Starters moved to canonical/conversation-starters. Six Knowledge bundles, source templates, domain validators and fixtures are preserved. No new runtime integration is configured.

Old build and distribution-validation scripts are superseded by the original GPT Byggaren engine 1.7.1. Old portable START-HERE is superseded by the generated entrypoint; the original instruction and Knowledge behavior remain. The source copy and Git history retain the originals. No domain material was deliberately deleted. One skill is sufficient because package creation, validation and prompt help share the same package contract. No separate Engine ZIP is warranted: scripts are target repository payload/validation code, not declared assistant runtime tools.

Real host compatibility and GitHub CI remain unverified until run there.

## Regression repairs

- Fixed broken quoting in the TOML validator in its source, payload template and Knowledge code block.
- Clarified verify/commit wording in the ZIP workflow document template and its Knowledge equivalent to satisfy the existing validator; behavior is unchanged.
- Added a fixture assembly regression check exercising all four original validators and Bash syntax checks.

## Local gate

Canonical engine self-test, canonical lint (zero errors, one intentional PLACEHOLDER warning for prompt examples), six runtime builds, generated delivery validation, ZIP CRC and SHA-256 checks, and four domain validators passed. No nested ZIPs in runtime distributions. GitHub CI and host acceptance are pending.
