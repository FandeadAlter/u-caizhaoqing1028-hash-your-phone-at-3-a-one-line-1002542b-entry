"""Portrait Mode at 3% — a one-line comedy entry.

A phone at 3% battery watches its owner open the camera instead of
reaching for a charger, and makes one final, very specific request.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DyingPhoneScene:
    """The three beats of the joke, kept separate so each can land."""

    battery_percent: int
    camera_betrayal: str
    requested_mode: str

    def assemble(self) -> str:
        """Build the single spoken line from its parts."""
        return (
            f"I'm at {self.battery_percent}%, and {self.camera_betrayal}"
            f"—at least use {self.requested_mode}."
        )


def build_line() -> str:
    scene = DyingPhoneScene(
        battery_percent=3,
        camera_betrayal="you opened the camera to film my death",
        requested_mode="portrait mode",
    )
    return scene.assemble()


def self_check(line: str) -> None:
    """Fail loudly if the line would break the contest rules."""
    assert line.strip() == line, "line must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "3%" in line, "the battery level must be named"
    assert "portrait mode" in line, "the final request must be named"


def write_entry(line: str) -> Path:
    """Write to the judge's output path, falling back to a local file."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    line = build_line()
    self_check(line)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
