import pygame as pg
import numpy as np
import cv2

def grayscale(surface: pg.Surface) -> pg.Surface:

    # Copy image so the original isn't modified
    surface = surface.copy()

    # Get RGB array (width, height, 3)
    arr = pg.surfarray.array3d(surface)

    # Calculate grayscale intensity
    gray = (
        0.299 * arr[:, :, 0] +
        0.587 * arr[:, :, 1] +
        0.114 * arr[:, :, 2]
    ).astype(np.uint8)

    # Copy intensity into all three channels
    gray_arr = np.stack((gray, gray, gray), axis=2)

    return pg.surfarray.make_surface(gray_arr)

def getBrightnessScore(pixel: pg.Color): 
    brightness = sum(pixel)

    percentage = brightness / (255 * 4) * 100
    return percentage


def toAsciiArt(img: pg.Surface, size: tuple[int, int] = (198, 108)):
    img = grayscale(img)
    img = pg.transform.rotate(img, 90)
    width, height = img.get_width(), img.get_height()

    brightnessRange = "@QO%#<*+=~-;:,. "[::-1]

    art = ""

    for x in range(width):
        if not x % 2:
            for y in range(height):
                perc = getBrightnessScore(img.get_at((x, y)))

                pixel = brightnessRange[int(perc / 100 * len(brightnessRange)) - 1]
                art += pixel
            art += "\n"
    
    return art


pg.init()

cap = cv2.VideoCapture(0)

while True:
    print("\033[H", end="")
    ret, frame = cap.read()

    if not ret:
        break

    # OpenCV uses BGR, Pygame expects RGB
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Convert NumPy array to Pygame Surface
    surface = pg.surfarray.make_surface(frame.swapaxes(0, 1))

    surface = pg.transform.scale(surface, (198, 108))
    print(
        toAsciiArt(
            surface
        )
    )