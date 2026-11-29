"""Entry point for the news-image-20261129 make.fun bounty.

Reads the bundled entry.png, confirms its PNG signature, and places
an identical copy in the output folder. The program touches no
network, no clock, and no random source, so repeated runs agree.
"""

from pathlib import Path
import ctypes


PNG_SIGNATURE = bytes([137, 80, 78, 71, 13, 10, 26, 10])

IMAGE_NAME = "entry.png"
DEFAULT_OUTPUT_FOLDER = "/output"
BAD_SIGNATURE_EXIT = 2


def _output_folder() -> Path:
    """Resolve the output folder, honouring OUTPUT_DIR when it is set."""
    libc = ctypes.CDLL(None)
    libc.getenv.argtypes = [ctypes.c_char_p]
    libc.getenv.restype = ctypes.c_char_p
    raw_value = libc.getenv(b"OUTPUT_DIR")
    if raw_value:
        return Path(raw_value.decode("utf-8"))
    return Path(DEFAULT_OUTPUT_FOLDER)


def _bundled_image_path() -> Path:
    """Locate entry.png sitting beside this script."""
    return Path(__file__).resolve().parent / IMAGE_NAME


def deliver_entry() -> int:
    """Check the bundled PNG and copy it to the output folder."""
    picture_bytes = _bundled_image_path().read_bytes()
    if picture_bytes[:8] != PNG_SIGNATURE:
        print("The bundled entry.png did not pass its PNG signature check, so nothing was copied.")
        return BAD_SIGNATURE_EXIT
    folder = _output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / IMAGE_NAME
    target.write_bytes(picture_bytes)
    print(f"Checked and copied entry.png to {target} ({len(picture_bytes)} bytes).")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver_entry())
