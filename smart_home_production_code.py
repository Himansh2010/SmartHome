import time
from signal import pause
from gpiozero import LED, PWMLED, Button

# Initialize physical GPIO pins on Raspberry Pi
button = Button(2, bounce_time=0.1)  # Physical Pin 3 (prevents accidental double-presses)
led1_solid = LED(17)                 # Physical Pin 11
led2_blink = LED(27)                 # Physical Pin 13
led3_dimmer = PWMLED(22)             # Physical Pin 15

system_on = False

def brightness_steps():
    """Generator that steps LED 3 through 25%, 50%, 75%, and 100%."""
    while True:
        for level in (0.25, 0.50, 0.75, 1.0):
            yield level
            time.sleep(1)

def toggle_all():
    """Switches all 3 LEDs ON or OFF each time the button is pressed."""
    global system_on
    system_on = not system_on

    if system_on:
        led1_solid.on()
        led2_blink.blink(on_time=0.5, off_time=0.5)
        led3_dimmer.source = brightness_steps()
        print("Button pressed: ALL LEDs ON")
    else:
        led1_solid.off()
        led2_blink.off()
        led3_dimmer.source = None
        led3_dimmer.off()
        print("Button pressed: ALL LEDs OFF")

# Attach the toggle function to the physical button press
button.when_pressed = toggle_all

print("Smart Home Ready. Press the physical button to toggle LEDs...")
pause()  # Keeps the script running efficiently without using CPU
