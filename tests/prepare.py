"""Print a paired-test prompt. No network, model, or shell calls."""
import argparse
import json
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, nargs="?", default=root.parent / "skills" / "astra-6-3")
    parser.add_argument("--ids", type=int, nargs="+", default=list(range(1, 9)))
    args = parser.parse_args()
    rows = json.loads((root / "cases.json").read_text(encoding="utf-8"))
    data = {str(r["id"]): r["input"] for r in rows if r["id"] in args.ids}
    if len(data) != len(args.ids):
        parser.error("Use distinct IDs from cases.json")
    files = [args.skill / "SKILL.md", *sorted((args.skill / "references").glob("*.md"))]
    skill = "\n".join(f.read_text(encoding="utf-8-sig") for f in files)
    prompt = (
        "Offline test. Use only the skill text below, already loaded in full. No tools. "
        "Answer each independent request as the skill would. Return just one JSON object "
        "mapping each ID to the exact response string, including any formatting.\n"
        + skill + "\nRequests:\n" + json.dumps(data, ensure_ascii=False)
    )
    sys.stdout.buffer.write(prompt.encode())


if __name__ == "__main__":
    main()
