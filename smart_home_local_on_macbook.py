import time
from flask import Flask, render_template_string
from gpiozero import Device, LED, PWMLED
from gpiozero.pins.mock import MockFactory, MockPWMPin

Device.pin_factory = MockFactory(pin_class=MockPWMPin)
app = Flask(__name__)

led1_solid = LED(17)
led2_blink = LED(27)
led3_dimmer = PWMLED(22)

system_on = False

def brightness_steps():
    """Generator that yields 25%, 50%, 75%, 100% repeatedly."""
    while True:
        for level in (0.25, 0.50, 0.75, 1.0):
            print(f"[LED 3 Brightness]: {int(level * 100)}%")
            yield level
            time.sleep(1)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Smart Home Multi-LED</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; }
        button { padding: 20px 40px; font-size: 20px; margin: 10px; cursor: pointer; border-radius: 8px; border: none; }
        .on { background-color: #4CAF50; color: white; }
        .off { background-color: #f44336; color: white; }
    </style>
</head>
<body>
    <h1>Smart Home Lighting System</h1>
    <p>Master Status: <strong>{{ status }}</strong></p>
    <a href="/all_on"><button class="on">Turn ALL ON</button></a>
    <a href="/all_off"><button class="off">Turn ALL OFF</button></a>
</body>
</html>
"""

@app.route("/")
def index():
    status = "ALL ON" if system_on else "ALL OFF"
    return render_template_string(HTML_PAGE, status=status)

@app.route("/all_on")
def all_on():
    global system_on
    system_on = True
    led1_solid.on()
    led2_blink.blink(on_time=0.5, off_time=0.5)
    led3_dimmer.source = brightness_steps()  # Runs in gpiozero's internal thread
    return index()

@app.route("/all_off")
def all_off():
    global system_on
    system_on = False
    led1_solid.off()
    led2_blink.off()
    led3_dimmer.source = None  # Stops the generator
    led3_dimmer.off()
    return index()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
