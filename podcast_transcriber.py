"""Group podcast lines into topic chapters."""
from __future__ import annotations

def chapters(lines: list[str]) -> list[dict]:
    found = []
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if line.lower().startswith("topic:"):
            title = line.split(":", 1)[1].strip()
            if not title:
                raise ValueError("topic title required")
            found.append({"title": title, "lines": []})
        elif not found:
            raise ValueError("topic must come first")
        else:
            found[-1]["lines"].append(line)
    if not found:
        raise ValueError("no topics")
    return found

def main() -> None:
    print(chapters(["Topic: Intro", "Welcome"]))

if __name__ == "__main__":
    main()
