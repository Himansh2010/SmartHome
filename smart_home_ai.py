import json
import queue
import sys
import time
import sounddevice as sd
from vosk import Model, KaldiRecognizer
from gpiozero import LED, PWMLED

# 1. Initialize the 3 LEDs on Raspberry Pi GPIO pins
led1_solid = LED(17)      # Physical Pin 11
led2_blink = LED(27)      # Physical Pin 13
led3_dimmer = PWMLED(22)  # Physical Pin 15

audio_queue = queue.Queue()

def brightness_steps():
    """Cycles LED 3 through 25%, 50%, 75%, and 100%."""
    while True:
        for level in (0.25, 0.50, 0.75, 1.0):
            yield level
            time.sleep(1)

def set_all_lights(state):
    """Master AI control for all 3 LEDs."""
    if state:
        led1_solid.on()
        led2_blink.blink(on_time=0.5, off_time=0.5)
        led3_dimmer.source = brightness_steps()
        print("[Voice AI] ALL LEDs ON")
    else:
        led1_solid.off()
        led2_blink.off()
        led3_dimmer.source = None
        led3_dimmer.off()
        print("[Voice AI] ALL LEDs OFF")

# 2. Load Offline Voice AI Model
MODEL_PATH = "vosk-model-small-en-us-0.15"
try:
    model = Model(MODEL_PATH)
except Exception:
    print(f"Error: Could not find '{MODEL_PATH}'. Make sure it is downloaded and unzipped in this folder.")
    sys.exit(1)

# Limit recognition strictly to smart-home commands for high accuracy and low CPU usage
ALLOWED_WORDS = '["lights", "light", "all", "turn", "switch", "on", "off", "solid", "blink", "blinking", "dim", "dimmer", "[unk]"]'
recognizer = KaldiRecognizer(model, 16000, ALLOWED_WORDS)

def audio_callback(indata, frames, time_info, status):
    if status:
        print(status, file=sys.stderr)
    audio_queue.put(bytes(indata))

def handle_voice_command(text):
    """Processes recognized voice commands."""
    if not text or text == "[unk]":
        return
    print(f"Heard: '{text}'")

    # Master All ON / All OFF
    if ("all" in text or "lights" in text or "light" in text) and "on" in text:
        set_all_lights(True)
    elif ("all" in text or "lights" in text or "light" in text) and "off" in text:
        set_all_lights(False)
    # Individual LED controls
    elif "solid" in text and "on" in text:
        led1_solid.on()
        print("[Voice AI] Solid LED ON")
    elif "solid" in text and "off" in text:
        led1_solid.off()
        print("[Voice AI] Solid LED OFF")
    elif "blink" in text and "on" in text:
        led2_blink.blink(on_time=0.5, off_time=0.5)
        print("[Voice AI] Blinking LED ON")
    elif "blink" in text and "off" in text:
        led2_blink.off()
        print("[Voice AI] Blinking LED OFF")
    elif "dim" in text and "on" in text:
        led3_dimmer.source = brightness_steps()
        print("[Voice AI] Dimmer LED ON")
    elif "dim" in text and "off" in text:
        led3_dimmer.source = None
        led3_dimmer.off()
        print("[Voice AI] Dimmer LED OFF")

# 3. Start Continuous Voice Listening Loop
print("Voice AI Smart Home Ready! Say 'lights on', 'lights off', 'solid on', 'blink on', or 'dim on'...")

try:
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype="int16",
                           channels=1, callback=audio_callback):
        while True:
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                handle_voice_command(result.get("text", ""))
except KeyboardInterrupt:
    set_all_lights(False)
    print("\nVoice AI Stopped.")
