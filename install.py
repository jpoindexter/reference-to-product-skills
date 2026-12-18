"""Install or remove local skills without overwriting existing entries."""
import argparse
import os
from pathlib import Path

PACK = Path(__file__).resolve().parent / "skills"


def install(home, remove=False):
    target = home / "skills"
    changes = []
    for source in sorted(PACK.glob("rtp-*")):
        if source.is_symlink() or not (source / "SKILL.md").is_file():
            raise SystemExit(f"Invalid skill at {source}")
        link = target / source.name
        owned = link.is_symlink() and Path(os.readlink(link)) == source
        if remove:
            if owned:
                changes.append((link, source))
        elif not owned:
            if link.exists() or link.is_symlink():
                raise SystemExit(f"Existing entry left untouched at {link}")
            changes.append((link, source))
    if changes and not remove:
        target.mkdir(parents=True, exist_ok=True)
    for link, source in changes:
        if remove:
            link.unlink()
        else:
            link.symlink_to(source, target_is_directory=True)
    return len(changes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    print(install(home, args.remove), "skill links changed")
