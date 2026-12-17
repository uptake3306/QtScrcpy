import os
import subprocess

if __name__ == '__main__':
    # Nearest tag reachable from HEAD; fall back to a valid version when the
    # checkout has no tags (forks, shallow clones, workflow_dispatch).
    result = subprocess.run(
        ['git', 'describe', '--tags', '--abbrev=0'],
        capture_output=True,
        text=True,
    )
    version = result.stdout.strip().lstrip('v') or '0.0.0'
    if not all(part.isdigit() for part in version.split('.')[:3]) or version.count('.') < 2:
        version = '0.0.0'

    version_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "../QtScrcpy/appversion"))
    with open(version_file, 'w') as f:
        f.write(version)
