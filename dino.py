
from PIL import Image
import subprocess
import time

WIDTH = 300
HEIGHT = 80

START_DETECT_X = 10
END_DETECT_X = 180

COOLDOWN = 0.5
LOOP_DELAY = 0.005

last_time = 0


def jump():
    subprocess.run(
        ["ydotool", "key", "57:1", "57:0"],
        check=True
    )


def dive():
    subprocess.run(
        ["ydotool", "key", "108:1"],
        check=True
    )

    time.sleep(0.5)

    subprocess.run(
        ["ydotool", "key", "108:0"],
        check=True
    )


def take_screenshot():
    subprocess.run(
        ["grim", "-g", "120,419 300x80", "/tmp/dino.png"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


def detect_bird(image, background):
    for x in range(START_DETECT_X, END_DETECT_X):

        for y in range(0, 20):

            pixel = image.getpixel((x, y))

            if pixel != background and (pixel == (83, 83, 83) or pixel == (172, 172, 172)):
                return True

    return False


def detect_cactus(image, background):
    for x in range(START_DETECT_X, END_DETECT_X):

        for y in range(40, HEIGHT):

            pixel = image.getpixel((x, y))

            if pixel != background:
                return True

    return False


print("Bot uruchomiony!")

while True:
    try:
        take_screenshot()

        image = Image.open("/tmp/dino.png").convert("RGB")

        background = image.getpixel((5, HEIGHT - 5))

        detected_cactus = detect_cactus(image, background)
        detected_bird = detect_bird(image, background)

        current_time = time.time()

        if current_time - last_time > COOLDOWN:

            if detected_cactus:
                print("Wykryto kaktusa!")
                jump()
                last_time = time.time()
                continue

            elif detected_bird:
                print("Wykryto ptaka!")
                dive()
                last_time = time.time()
                continue

        time.sleep(LOOP_DELAY)

    except KeyboardInterrupt:
        print("\nZatrzymano bota.")
        break

    except Exception as error:
        print("Błąd:", error)
        time.sleep(0.1)

