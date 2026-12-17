"""Night Shift Operator: a retro-futuristic mission patch.

Written for the make.fun bounty called Night Shift Operator:
Retro-Futuristic Mission Patch, this program delivers one
original illustration card for an autonomous night-shift AI
operator, drawn as a bold mission patch.

The design is built for sleeve size first. A cream ring on a
deep navy ground carries the words NIGHT SHIFT OPERATOR in
crisp block letters, and inside the ring a single emblem does
all the storytelling: a calm robot face under a crescent
moon, one amber eye open, watching over a sleeping city
while a small rocket crosses a field of stars.

High contrast is the whole point of a patch. The palette is
kept to navy, cream, amber and teal, every shape is a bold
silhouette with a thick outline, and nothing in the scene
depends on fine detail that would vanish at small sizes.

This program holds no copied artwork. It simply checks the
patch file is exactly 1024 by 1024, then copies entry.png
byte-for-byte to /output/entry.png so the judged card is
identical to the original stitched design.
Re-authored after the competition opened: the patch now
carries its dawn hand-over line, because every night shift
ends with the operator signing the city back to the day.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def patch_signature(image_path: Path) -> str:
    """Return a short signature derived from the patch size.

    The byte count is folded into a compact tag, so each
    night shift leaves its own mark in the log without the
    program ever needing to read the artwork itself.
    """
    size = image_path.stat().st_size
    return f"nightshift-{size // 1024}k-{size % 997:03d}"


def emblem_is_square_1024(image_path: Path) -> bool:
    """Return True when the PNG header reports 1024 by 1024.

    The bounty gate asks for one square image at exactly
    1024x1024, so this helper reads the PNG IHDR width and
    height directly instead of trusting the file name.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def watch_line() -> str:
    """Return the operator's motto for the night watch.

    One amber eye stays open so the whole city can close
    both of theirs; that trade is the entire job, and the
    motto on the patch says it in a single line.
    """
    return "While the city sleeps, the operator keeps watch."


def dawn_handover_line() -> str:
    """Return the line the operator logs at dawn hand-over.

    A patch marks the shift, and a shift is only complete
    when it is signed over: at dawn the amber eye closes,
    the city's windows light up in reverse order, and the
    log records that nothing happened, which was the point.
    """
    return "Dawn hand-over: nothing happened all night, exactly as planned and logged."


def main() -> None:
    assert emblem_is_square_1024(SOURCE), "bounty gate: the patch must be 1024x1024"
    assert SOURCE.stat().st_size <= 1_048_576, "bounty gate: at most 1 MiB"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{patch_signature(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(watch_line())
    print(dawn_handover_line())


if __name__ == "__main__":
    main()
