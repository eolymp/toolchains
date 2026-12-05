import importlib.metadata
import pathlib
import shutil
import subprocess
import sys
import sysconfig

requirements = pathlib.Path(sys.argv[1])
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--no-deps', '--only-binary=:all:', '--require-hashes', '--no-cache-dir', '--disable-pip-version-check', '--no-warn-script-location', '-r', str(requirements)], check=True)

site = pathlib.Path(sysconfig.get_paths()['purelib'])
for package in ('numpy', 'pandas'):
    for tests in [path for path in (site / package).rglob('tests') if path.is_dir()]:
        shutil.rmtree(tests, ignore_errors=True)

for line in requirements.read_text().splitlines():
    if '==' not in line:
        continue
    meta = importlib.metadata.metadata(line.split('==')[0])
    print(f"{meta['Name']}\t{meta['Version']}\t{meta.get('License-Expression') or meta.get('License') or ''}")
