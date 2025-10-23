import urllib.parse
import subprocess
from typing import Final


COMMAND: Final[str] = (
    "plutil -extract "
    '"AllSpacesAndDisplays.Desktop.Content.Choices.0.Configuration" raw '
    '"~/Library/Application Support/com.apple.wallpaper/Store/Index.plist" '
    '| base64 --decode | plutil -extract "url.relative" raw -'
)


def url_decode(s: str) -> str:
    return urllib.parse.unquote(s)


def strip_file_prefix(s: str) -> str:
    prefix: Final[str] = "file://"
    if len(s) >= len(prefix) and s[: len(prefix)] == prefix:
        return s[len(prefix) :]
    return s


def get_current_bg_path() -> str:
    res = subprocess.run(["bash", "-c", COMMAND], capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(
            f"bash return code = {res.returncode}: "
            f"{res.stdout.decode()}, {res.stderr.decode()}"
        )

    return res.stdout.decode().rstrip()
