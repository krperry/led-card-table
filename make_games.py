"""Brings the card games up to date in games/, for the maker of the table.

    uv run make_games.py            from the folders beside this one
    uv run make_games.py FOLDER     from the folders in FOLDER

The table needs nothing outside its own folder, so it has a copy of each
game: its program and the words of its help. This script makes the copies,
asks each game about its types and records, and writes games_imports.py,
which tells PyInstaller the libraries that the games use.
"""
import ast
import shutil
import subprocess
import sys
from pathlib import Path

from catalog import KNOWN, is_game

HERE = Path(__file__).parent
# A game that is packed alone finds its files through sys._MEIPASS. Here
# that is the folder of the table, so the game must use its own.
ALONE = 'getattr(sys, "_MEI' + 'PASS", Path(__file__).parent)'
TOGETHER = "Path(__file__).parent"
HEAD = '''"""Made by make_games.py. PyInstaller reads it; nothing runs it."""
# ruff: noqa
'''


def copy_game(source: Path, target: Path) -> set[str]:
    """Copy a game. Returns its imports, but not those of its own files."""
    if target.exists():
        shutil.rmtree(target)
    (target / "assets").mkdir(parents=True)
    for name in ("help.html", "announcement.txt"):
        shutil.copyfile(source / "assets" / name, target / "assets" / name)
    shutil.copyfile(source / "LICENSE", target / "LICENSE")
    scripts = [path for path in sorted(source.glob("*.py"))
               if not path.name.startswith("make_")]
    own, imports = {path.stem for path in scripts}, set()
    for script in scripts:
        text = script.read_text(encoding="utf-8").replace(ALONE, TOGETHER)
        (target / script.name).write_text(text, encoding="utf-8",
                                          newline="\n")
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.Import):
                imports |= {f"import {name.name}" for name in node.names
                            if name.name.split(".")[0] not in own}
            elif isinstance(node, ast.ImportFrom) and not node.level \
                    and node.module.split(".")[0] not in own:
                imports.add(ast.unparse(node))
    return imports


def main() -> None:
    place = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent
    imports: set[str] = set()
    for folder, title, *_ in KNOWN:
        source = place / folder
        if not is_game(source):
            print(f"{title}: not found in {place}, so left as it is")
            continue
        target = HERE / "games" / folder
        imports |= copy_game(source, target)
        subprocess.run([sys.executable, str(HERE / "main.py"), "--card",
                        folder, "--describe", str(target / "table.json")],
                       check=True, stdout=subprocess.DEVNULL)
        print(f"{title}: copied")
    (HERE / "games_imports.py").write_text(
        HEAD + "\n".join(sorted(imports)) + "\n", encoding="utf-8",
        newline="\n")


if __name__ == "__main__":
    main()
