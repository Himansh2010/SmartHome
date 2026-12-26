# Raspberry Pi Smart Home LED Controller (Offline Voice-AI Edition)

A hands-free, offline voice-controlled smart home lighting project built for the **Raspberry Pi** using Python, `gpiozero`, and **Vosk** speech recognition. Using a USB microphone, spoken commands control three LEDs either all together or individually without requiring an internet connection or cloud API keys:

* **LED 1 (GPIO 17):** Solid continuous light
* **LED 2 (GPIO 27):** Blinking light (0.5s ON / 0.5s OFF)
* **LED 3 (GPIO 22):** Stepped PWM brightness cycle (`25% -> 50% -> 75% -> 100%`)

---

## 1. Project Files

* `voice_smart_home.py` — Main Python script handling continuous audio capture, offline Vosk speech recognition, and 3-LED GPIO control.
* `vosk-model-small-en-us-0.15/` — Extracted offline English acoustic and language model directory.
* `README_VOICE_AI.md` — Hardware setup, GPIO pinout diagram, model installation, and voice command reference.

---

## 2. Hardware Requirements

* **Raspberry Pi** (Pi 3, Pi 4, Pi 5, or Pi Zero 2 W) running Raspberry Pi OS
* **1x USB Microphone** (or USB webcam with built-in microphone)
* **3x Standard 5mm LEDs** (e.g., Red, Yellow, Green)
* **3x Resistors** (`220Ω` to `330Ω`) to limit current to the LEDs
* **Breadboard & Jumper Wires** (Male-to-Female and Male-to-Male)

---

## 3. Raspberry Pi GPIO Pinout & Wiring Diagram

### Pin Mapping Summary

| Component | Function | BCM GPIO Pin | Physical Pin | Connection Details |
| :--- | :--- | :--- | :--- | :--- |
| **USB Mic** | Voice Input | USB Port | **USB-A Port** | Plugged into any available USB port on the Raspberry Pi |
| **LED 1** | Solid Light | `GPIO 17` | **Pin 11** | Anode (`+`) via `220Ω` resistor -> Pin 11; Cathode (`-`) -> `GND` |
| **LED 2** | Blinking Light | `GPIO 27` | **Pin 13** | Anode (`+`) via `220Ω` resistor -> Pin 13; Cathode (`-`) -> `GND` |
| **LED 3** | Brightness Cycle | `GPIO 22` | **Pin 15** | Anode (`+`) via `220Ω` resistor -> Pin 15; Cathode (`-`) -> `GND` |
| **Ground** | Common Ground | `GND` | **Pin 6** | Shared ground rail on breadboard |

### Visual Wiring Diagram

```text
                  Raspberry Pi 40-Pin Header (Top Left)
                       +-----+-----+
                  3.3V | 1   | 2   | 5V
                GPIO 2 | 3   | 4   | 5V
                GPIO 3 | 5   | 6   | GND --------+
                GPIO 4 | 7   | 8   | GPIO 14     |
                   GND | 9   | 10  | GPIO 15     |
    [LED 1] -- GPIO 17 | 11  | 12  | GPIO 18     |
    [LED 2] -- GPIO 27 | 13  | 14  | GND         |
    [LED 3] -- GPIO 22 | 15  | 16  | GPIO 23     |
                       +-----+-----+             |
                                                 v
  Breadboard Wiring:                     (Common GND Rail)
                                                 |
  GPIO 17 (Pin 11) ---[ 220Ω ]---(>| LED 1 )-----+
  GPIO 27 (Pin 13) ---[ 220Ω ]---(>| LED 2 )-----+
  GPIO 22 (Pin 15) ---[ 220Ω ]---(>| LED 3 )-----+

  [USB Microphone] ---> Plugged into Raspberry Pi USB Port
```

> **LED Polarity Tip:** Connect the **longer leg** (`+` / Anode) to the resistor/GPIO pin, and the **shorter leg** (`-` / Cathode, next to the flat edge on the plastic rim) to the `GND` rail.

---

## 4. Installation & Model Setup

1. **Install system dependencies and Python libraries:**
   ```bash
   sudo apt-get update
   sudo apt-get install -y python3-gpiozero libportaudio2 wget unzip
   pip install vosk sounddevice
   ```
2. **Download and extract the offline English Vosk model (~40MB) inside your project folder:**
   ```bash
   cd ~/SmartHome
   wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
   unzip vosk-model-small-en-us-0.15.zip
   ```
   *(Ensure `voice_smart_home.py` and the unzipped `vosk-model-small-en-us-0.15` folder sit side by side in the same directory.)*

---

## 5. How to Run & Supported Voice Commands

1. Start the voice recognition listener:
   ```bash
   cd ~/SmartHome
   python3 voice_smart_home.py
   ```
2. Speak clearly toward the USB microphone using any of the following commands:

| Target | Turn ON Command | Turn OFF Command | Behavior |
| :--- | :--- | :--- | :--- |
| **All LEDs (Master)** | *"Lights on"*, *"Turn all lights on"* | *"Lights off"*, *"Switch all off"* | Controls all 3 LEDs simultaneously |
| **LED 1 (Solid)** | *"Solid on"* | *"Solid off"* | Constant illumination on `GPIO 17` |
| **LED 2 (Blinking)** | *"Blink on"* | *"Blink off"* | `0.5s` ON / `0.5s` OFF pulse on `GPIO 27` |
| **LED 3 (Dimmer)** | *"Dim on"* | *"Dim off"* | Loops `25% -> 50% -> 75% -> 100%` on `GPIO 22` |

3. **Exit:** Press `Ctrl + C` in the terminal to turn off all LEDs and shut down the audio stream cleanly.
