"""A mission patch for the one employee who never sees daylight.

Real mission patches compress a whole job into a circle you
can read from across a room, and this one is designed to
that standard. The ring carries the title in block capitals.
Inside it, a single robot face keeps the watch: one amber
eye open over a sleeping skyline, a crescent moon and a
small rocket crossing the stars behind it. The palette is
rationed to navy, cream, amber, teal and one red band, and
every shape is drawn as a bold silhouette, because detail
that disappears at sleeve size is detail that should never
have been there. The program's role is custodial only: it
verifies the file is exactly 1024 by 1024 and within the
size gate, then copies entry.png byte-for-byte to the
output path so the judged card matches the design exactly.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def receipt_tag(image_path: Path) -> str:
    """Derive a small receipt tag from the patch's byte count.

    Each exported version of the patch leaves a slightly
    different file size behind, so the tag gives every
    night shift its own line in the log book.
    """
    size = image_path.stat().st_size
    return f"patch-receipt:{size // 1024}kb+{size % 1024}b#{size % 89:02d}"


def motto_line() -> str:
    """State the bargain the patch exists to commemorate.

    One eye stays open so that thousands can stay shut;
    that exchange is the entire job description of a night
    operator, and the motto keeps it to a single breath.
    """
    return "One eye open, so the whole city can keep both of theirs shut."


def dawn_log_line() -> str:
    """Write the log entry the operator files at sunrise.

    The perfect night shift produces an empty incident log,
    and the dawn entry says so with pride: nothing happened,
    nobody woke, and the watch is handed back intact.
    """
    return "Dawn log: zero incidents, zero alarms, the watch handed back intact."


def header_says_square_1024(image_path: Path) -> bool:
    """Read the PNG header and confirm the patch is 1024 by 1024.

    The gate is exact about dimensions, so this helper
    trusts the IHDR chunk inside the file over any claim
    made by a folder name or a file listing.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def main() -> None:
    assert header_says_square_1024(SOURCE), "bounty gate: the patch must be 1024x1024"
    assert SOURCE.stat().st_size <= 1_048_576, "bounty gate: at most 1 MiB"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{receipt_tag(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(motto_line())
    print(dawn_log_line())


if __name__ == "__main__":
    main()
