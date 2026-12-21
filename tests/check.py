"""Offline checks only. Run from the project root."""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path("skills/astra-6-3")
body = (root / "SKILL.md").read_text("utf8")
assert body.startswith("---\nname: astra-6-3\ndescription: ")
assert len(body.split("---\n")[1]) < 1024
assert "$astra-6-3" in (root / "agents/openai.yaml").read_text("utf8")
for ref in (root / "references").glob("*.md"):
    assert ref.relative_to(root).as_posix() in body
for path in Path(".").rglob("*.md"):
    if ".git" in path.parts:
        continue
    for link in re.findall(r"\]\(([^)]+)\)", path.read_text("utf8")):
        if not link.startswith(("https://", "#")):
            assert (path.parent / link.split("#")[0]).exists(), link
cases = json.loads(Path("tests/cases.json").read_text("utf8"))
assert len({row["id"] for row in cases}) == len(cases) >= 42
assert set(range(35, 43)) <= {row["id"] for row in cases}
astra = (root / "references/astra.md").read_text("utf8")
for route in ("guides/latest-model", "guides/persistent-reasoning",
              "models/gpt-6.3-astra", "guides/prompt-engineering"):
    url = "https://developers.openai.com/api/docs/" + route
    for document in (astra, Path("README.md").read_text("utf8"),
                     Path("README.ru.md").read_text("utf8")):
        assert f"({url})" in document, url
assert all(row["input"] and row["expect"] and row["route"] for row in cases)
for lang, name in [("en", "index"), ("ru", "ru")]:
    html = Path(f"docs/{name}.html").read_text("utf8")
    assert f'lang="{lang}"' in html and html.count("<article") == 4
    for anchor in re.findall(r'href="#([^"]+)"', html):
        assert f'id="{anchor}"' in html
    command = re.search(r"npx [^<]+", html)[0]
    assert " ".join(command.split()) in Path("README.md" if lang == "en" else "README.ru.md").read_text("utf8")
for image in Path("docs").glob("*.svg"):
    ET.parse(image)
print(f"{len(cases)} cases, skill metadata, links and site assets checked.")
