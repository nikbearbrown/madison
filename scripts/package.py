"""Build or verify the standalone Madison ZIP; standard library only."""
import argparse
import io
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "madison"
DOWNLOAD = ROOT / "downloads" / "madison.zip"


def package():
    paths = [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))]
    data = {p.relative_to(SKILL.parent).as_posix(): p.read_bytes() for p in paths}
    entry = data["madison/SKILL.md"].decode()
    cards = data["madison/references/workflows.md"].decode()
    routes = re.findall(r"^- \*\*.*?\*\*: `([a-z-]+)`$", entry, re.M)
    headings = re.findall(r"^## ([a-z-]+)$", cards, re.M)
    if not routes or len(routes) != len(set(routes)) or sorted(routes) != sorted(headings):
        raise ValueError("Task names are missing, duplicated, or do not match workflow cards.")
    tutorial_text = data["madison/references/tutorials.md"].decode()
    tutorials = re.findall(r"^## ([a-z-]+)$", tutorial_text, re.M)
    if sorted(tutorials) != sorted(routes):
        raise ValueError("Every task needs exactly one pre-written tutorial.")
    for route in tutorials:
        case = re.search(rf"^## {route}\n(.*?)(?=^## |\Z)", tutorial_text, re.M | re.S).group(1)
        for label in ("Task", "Example output", "Your check", "Figma route"):
            if case.count(f"**{label}:**") != 1:
                raise ValueError(f"{route}: expected exactly one tutorial field {label}.")
        if f"`Madison tutorial {route}`" not in case:
            raise ValueError(f"{route}: missing runnable tutorial phrase.")
    for heading in headings:
        card = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", cards, re.M | re.S).group(1)
        for role in ("You decide", "AI helps", "You check"):
            if card.count(f"**{role}:**") != 1:
                raise ValueError(f"{heading}: expected exactly one {role} step.")
    for file, content in data.items():
        for target in re.findall(r"\]\((?!https?://)([^)]+\.md)\)", content.decode()):
            dest = (Path(file).parent / target).as_posix()
            if dest not in data:
                raise ValueError(f"Missing reference: {file} → {dest}")
    buffer = io.BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_DEFLATED) as output:
        for name, content in sorted(data.items()):
            info = ZipInfo(name)
            info.compress_type = ZIP_DEFLATED
            output.writestr(info, content)
    return buffer.getvalue(), len(routes), len(data)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    opts = ap.parse_args()
    expected, routes, files = package()
    if opts.check:
        with ZipFile(io.BytesIO(expected)) as wanted, ZipFile(DOWNLOAD) as actual:
            if actual.testzip() or actual.namelist() != wanted.namelist() or any(
                actual.read(name) != wanted.read(name) for name in wanted.namelist()
            ):
                raise ValueError("Download is corrupt or does not match the skill source.")
    else:
        DOWNLOAD.parent.mkdir(exist_ok=True)
        DOWNLOAD.write_bytes(expected)
    print(f"Verified {routes} task routes with worked tutorials and Figma options, {files} packaged files, and human/AI checkpoints.")


if __name__ == "__main__":
    main()
