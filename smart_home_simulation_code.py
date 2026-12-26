import time
from gpiozero import LED, PWMLED

# Initialize physical GPIO pins on Raspberry Pi
led1_solid = LED(17)      # Physical Pin 11
led2_blink = LED(27)      # Physical Pin 13
led3_dimmer = PWMLED(22)  # Physical Pin 15

def brightness_steps():
    while True:
        for level in (0.25, 0.50, 0.75, 1.0):
            yield level
            time.sleep(1)

def all_on():
    led1_solid.on()
    led2_blink.blink(on_time=0.5, off_time=0.5)
    led3_dimmer.source = brightness_steps()
    print("All LEDs ON")

def all_off():
    led1_solid.off()
    led2_blink.off()
    led3_dimmer.source = None
    led3_dimmer.off()
    print("All LEDs OFF")

# Simple terminal control loop
while True:
    command = input("Type 'on', 'off', or 'exit': ").strip().lower()
    if command == "on":
        all_on()
    elif command == "off":
        all_off()
    elif command == "exit":
        all_off()
        break
