# button_demo.py
# Types a message only when the BOOT button is pressed,
# instead of running every time the board is plugged in.
# Run on your own computer only.

import time
import board
import digitalio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

# BOOT button on the Trinkey. Reads False when pressed (pull-up).
button = digitalio.DigitalInOut(board.BUTTON)
button.switch_to_input(pull=digitalio.Pull.UP)

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

while True:
    if not button.value:  # button pressed
        layout.write("Button pressed: this USB typed by itself.")
        while not button.value:  # wait for release so it types only once
            time.sleep(0.05)
        time.sleep(0.3)
    time.sleep(0.05)
