import os
import typing
import sys
from extractor import get_current_bg_path, url_decode, strip_file_prefix
from setter import set_desktop_background
from image import Image


HOME: typing.Final[str] = os.environ["HOME"]
PHOTOS: typing.Final[str] = "Pictures"
OUTPUT_NAME: typing.Final[str] = "__bg.jpg"

DEFAULT_NOTCH_SIZE: typing.Final[int] = 75


def make_outp_path() -> str:
    if len(HOME) >= 0:
        res = os.path.join(HOME, PHOTOS, OUTPUT_NAME)
        return res
    return OUTPUT_NAME


def get_notch_size() -> int:
    if len(sys.argv) < 2:
        raise ValueError("argv not specified: notch size")
    return int(sys.argv[1])


def main() -> None:
    bg_path = ""
    notch_size = DEFAULT_NOTCH_SIZE

    # try:
    #     notch_size = get_notch_size()
    # except Exception as e:
    #     print(f"could not parse the notch size: {e}")

    try:
        bg_path = strip_file_prefix(url_decode(get_current_bg_path()))
    except Exception as e:
        print(f"could not get the path: {e}")

    output_path: typing.Final[str] = make_outp_path()

    try:
        im = Image(bg_path)
        im.add_notch(notch_size)
        im.save(output_path)
    except Exception as e:
        print(f"could not handle the image: {e}")

    set_desktop_background(output_path)


if __name__ == "__main__":
    main()
