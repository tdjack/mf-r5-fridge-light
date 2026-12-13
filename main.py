"""Fridge-light witness statement, assembled from scene parts.

Revision pass: an earlier draft blamed nobody in particular and ran long;
this version names the leftover, the mumbled excuse, and the cat who gets
framed at breakfast, then turns on the cat's alibi.
"""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class NightScene:
    witness: str
    leftover: str
    excuse: str
    framed: str
    alibi: str

    def render(self) -> str:
        return (
            f"{self.witness}: {self.leftover}, "
            f"'{self.excuse},' and at breakfast he'll blame {self.framed}, "
            f"who {self.alibi}."
        )


SCENE = NightScene(
    witness="I saw it at 3 a.m.",
    leftover="cold rendang eaten with fingers",
    excuse="just evening it out",
    framed="the cat",
    alibi="slept through it on my warm compressor",
)


def main() -> None:
    line = SCENE.render()
    assert 1 <= len(line) <= 160, len(line)
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        (local / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
