"""Write one loading-screen tip for make.fun."""

import os
from pathlib import Path

TEXT = "You save the good towel for guests; they use it to dry the dog you said you didn't have."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
