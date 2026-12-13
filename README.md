# rubber-ducky-trinkey

CircuitPython USB HID demos on an Adafruit Trinkey QT2040, built to learn how rubber-ducky-style devices work and how to defend against them.

Small CircuitPython scripts that make the Trinkey act as a USB keyboard, used only on my own computer.

## Hardware and software
- Adafruit Trinkey QT2040 (RP2040)
- CircuitPython 11.0.0
- Adafruit HID library (`adafruit_hid`)
- Tested on my own MacBook Pro only

## Scripts
- `hello.py`: types a short message into a text editor. First test that the board works as a keyboard.
- `open_website.py`: opens Spotlight, launches Safari and loads a webpage. Practice with shortcuts and timing.
- `awareness_demo.py`: opens TextEdit and types a message explaining that a USB device can type on a computer by itself.
- `button_demo.py`: waits for the BOOT button and types a message only when pressed.

## What I learned
- A computer trusts a USB device that identifies itself as a keyboard.
- Timing matters: scripts need delays so the computer is ready for each keystroke.
- Triggering on a button press makes the device much easier to control.

## Defenses
- Don't plug in USB devices you don't trust or can't identify.
- Organizations can restrict USB ports or allow only approved devices.
- Endpoint tools can flag devices that suddenly act like a keyboard.
- User awareness training makes these attacks less likely to work.

## Ethics
All scripts are harmless demos, run only on my own computer. Don't use anything here on a device you don't own or have written permission to test.
