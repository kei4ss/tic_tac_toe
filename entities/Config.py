from pygame import image as pg_image
from pathlib import PurePath

class Config:
    blockDimensions = (150, 150)
    SCREEN_WIDTH = blockDimensions[0] * 3
    SCREEN_HEIGHT = blockDimensions[1] * 3 + blockDimensions[1]

    block_images_storaged = {
        'blanck': pg_image.load(PurePath("source", "img", "blanck.png")),
        'selected': pg_image.load(PurePath("source", "img", "selected.png")),
        'x': pg_image.load(PurePath("source", "img", "x.png")),
        'o': pg_image.load(PurePath("source", "img", "o.png"))
    }