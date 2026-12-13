# open_website.py
# Uses macOS Spotlight to open Safari, then goes to a webpage.
# Practice with keyboard shortcuts and timing. Run on your own Mac only.

import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

time.sleep(3)  # delay before starting

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

kbd.send(Keycode.COMMAND, Keycode.SPACE)  # open Spotlight
time.sleep(0.7)
layout.write("Safari")
time.sleep(0.5)
kbd.send(Keycode.ENTER)                   # launch Safari
time.sleep(2)
kbd.send(Keycode.COMMAND, Keycode.L)      # select the address bar
time.sleep(0.5)
layout.write("circuitpython.org")
kbd.send(Keycode.ENTER)                   # load the page
