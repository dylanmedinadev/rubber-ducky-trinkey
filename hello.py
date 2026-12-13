# hello.py
# First test: makes the Trinkey act as a USB keyboard and type a message.
# Click into a blank text editor window after saving to see it type.

import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

time.sleep(3)  # gives time to click into a text window

kbd = Keyboard(usb_hid.devices)  # the board registers as a keyboard
layout = KeyboardLayoutUS(kbd)   # US keyboard layout for typing text

layout.write("Hello from my Trinkey!")
