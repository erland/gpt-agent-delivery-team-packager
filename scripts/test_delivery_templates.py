#!/usr/bin/env python3
"""Assemble the maintained templates against the supplied fixture and validate the payload."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
templates = root / 'templates'
with tempfile.TemporaryDirectory() as temp:
    target = Path(temp) / 'project'
    shutil.copytree(root / 'fixtures/minimal-fake-project', target)
    shutil.copy2(templates / 'AGENTS.md', target / 'AGENTS.md')
    for folder in ('docs', 'scripts'):
        for src in (templates / folder).rglob('*'):
            if src.is_file():
                dst = target / folder / src.relative_to(templates / folder)
                dst.parent.mkdir(parents=True, exist_ok=True)
                # Retain supplied functional specification and plan.
                if not dst.exists():
                    shutil.copy2(src, dst)
    (target / '.codex/agents').mkdir(parents=True)
    shutil.copy2(templates / 'codex/config.toml', target / '.codex/config.toml')
    shutil.copytree(templates / 'codex-agents', target / '.codex/agents', dirs_exist_ok=True)
    with (target / '.gitignore').open('a') as f:
        f.write('\n' + (templates / 'git/gitignore-section.txt').read_text())
    for path in (target / 'scripts').glob('*.sh'):
        path.chmod(0o755)
        subprocess.run(['bash', '-n', str(path)], check=True)
    for validator in sorted((root / 'scripts').glob('validate-*.py')):
        subprocess.run([sys.executable, '-B', str(validator), str(target)], check=True)
    assert (target / 'docs/functional-specification.md').read_bytes() == (root / 'fixtures/minimal-fake-project/docs/functional-specification.md').read_bytes()
    assert (target / 'docs/development-plan.md').read_bytes() == (root / 'fixtures/minimal-fake-project/docs/development-plan.md').read_bytes()
print('Delivery template fixture and four domain validators passed.')
