"""Expiration Date Content — a one-line comedy entry.

A phone at 3% battery watches its owner choose video over a charger,
and delivers its final review of that decision.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable


@dataclass(frozen=True)
class Beat:
    """One sentence of the joke, tagged with the role it plays."""

    role: str
    text: str

    def render(self) -> str:
        # Collapse any internal whitespace runs so the joined line
        # can never gain double spaces or stray newlines from a beat.
        return " ".join(self.text.split())


def scene_beats() -> tuple[Beat, ...]:
    """Return the joke in order: status, betrayal, verdict."""
    return (
        Beat(role="status", text="Battery: 3%."),
        Beat(role="betrayal", text="You chose video."),
        Beat(
            role="verdict",
            text="Bold of you to make my expiration date content.",
        ),
    )


EXPECTED_ROLES = ("status", "betrayal", "verdict")


def assemble(beats: Iterable[Beat]) -> str:
    """Join rendered beats into the single spoken line."""
    beat_list = list(beats)
    roles = [beat.role for beat in beat_list]
    if len(set(roles)) != len(roles):
        raise ValueError(f"beat roles must be unique, got {roles}")
    if tuple(roles) != EXPECTED_ROLES:
        raise ValueError(f"beat roles must be {EXPECTED_ROLES}, got {tuple(roles)}")
    parts = [beat.render() for beat in beat_list]
    if not parts or any(not part for part in parts):
        raise ValueError("every beat must contribute non-empty text")
    return " ".join(parts)


def build_line() -> str:
    return assemble(scene_beats())


# --- Validation: one small checker per contest rule -----------------------

def check_no_surrounding_whitespace(line: str) -> None:
    assert line.strip() == line, "line must not have surrounding whitespace"


def check_single_line(line: str) -> None:
    assert "\n" not in line and "\r" not in line, "line must be one line"


def check_length(line: str) -> None:
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"


def check_battery_named(line: str) -> None:
    assert "3%" in line, "the battery level must be named"


def check_video_named(line: str) -> None:
    assert "video" in line.lower(), "the owner's choice must be named"


def check_sentence_count(line: str) -> None:
    sentences = [part for part in line.split(".") if part.strip()]
    assert len(sentences) == 3, f"expected 3 beats, got {len(sentences)}"
    assert line.endswith("."), "line must end with a full stop"


CHECKS: tuple[Callable[[str], None], ...] = (
    check_no_surrounding_whitespace,
    check_single_line,
    check_length,
    check_battery_named,
    check_video_named,
    check_sentence_count,
)


def self_check(line: str, checks: Iterable[Callable[[str], None]] = CHECKS) -> str:
    """Run every rule checker; return the line unchanged if all pass."""
    for check in checks:
        check(line)
    return line


# --- Output ---------------------------------------------------------------

def candidate_targets() -> tuple[Path, Path]:
    """Judge's output path first, local file as fallback."""
    return Path("/output/entry.txt"), Path("entry.txt")


def write_entry(line: str) -> Path:
    """Write to the first writable target and report which one was used."""
    last_error: OSError | None = None
    for target in candidate_targets():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:
            last_error = exc
    raise OSError("no writable output target") from last_error


def main() -> None:
    line = self_check(build_line())
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
