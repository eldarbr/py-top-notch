import PIL.Image as PImage
import PIL.ImageDraw as PImageDraw
import typing


BLACK_FILL: typing.Final[tuple[int, int, int]] = (0, 0, 0)


class Image:
    def __init__(self, path: str):
        self._image = PImage.open(path)

    def add_notch(self, size: int):
        myX, myY = self._image.size
        if size > myY:
            raise ValueError("notch is bigger than the image")

        draw = PImageDraw.ImageDraw(self._image)
        draw.rectangle([0, 0, myX, size], fill=BLACK_FILL)

    def save(self, path: str) -> None:
        self._image.save(path)
