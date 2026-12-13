# awareness_demo.py
# Security awareness demo: a USB device can type on a computer by itself.
# Opens TextEdit on macOS and types a short warning message.
# Run on your own Mac only.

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
layout.write("TextEdit")
time.sleep(0.5)
kbd.send(Keycode.ENTER)                   # launch TextEdit
time.sleep(2)
kbd.send(Keycode.COMMAND, Keycode.N)      # new document
time.sleep(1)
layout.write("This USB just typed on your computer by itself.\n")
layout.write("A real attacker could have done much worse.\n")
layout.write("Never plug in a USB drive you don't trust.")
