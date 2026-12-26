# Raspberry Pi Smart Home LED Controller (Push Button Edition)

A hardware-triggered smart home lighting project built for the **Raspberry Pi** using Python and `gpiozero`. Pressing a physical tactile push button toggles three LEDs simultaneously, each running a distinct lighting behavior:

* **LED 1 (GPIO 17):** Solid continuous light
* **LED 2 (GPIO 27):** Blinking light (0.5s ON / 0.5s OFF)
* **LED 3 (GPIO 22):** Stepped PWM brightness cycle (`25% -> 50% -> 75% -> 100%`)

---

## 1. Project Files

* `button_smart_home.py` — Main Python script handling the push-button interrupt and 3-LED lighting behaviors.
* `README_BUTTON.md` — Hardware setup, GPIO pinout diagram, and usage documentation.

---

## 2. Hardware Requirements

* **Raspberry Pi** (Pi 3, Pi 4, Pi 5, or Pi Zero 2 W) running Raspberry Pi OS
* **3x Standard 5mm LEDs** (e.g., Red, Yellow, Green)
* **3x Resistors** (`220Ω` to `330Ω`) to limit current to the LEDs
* **1x Tactile Push Button Switch** (2-pin or 4-pin momentary switch)
* **Breadboard & Jumper Wires** (Male-to-Female and Male-to-Male)

---

## 3. Raspberry Pi GPIO Pinout & Wiring Diagram

### Pin Mapping Summary

| Component | Function | BCM GPIO Pin | Physical Pin | Connection Details |
| :--- | :--- | :--- | :--- | :--- |
| **Push Button** | Master Toggle | `GPIO 2` | **Pin 3** | Leg 1 -> Pin 3; Leg 2 -> `GND` *(Uses Pi's internal pull-up resistor)* |
| **LED 1** | Solid Light | `GPIO 17` | **Pin 11** | Anode (`+`) via `220Ω` resistor -> Pin 11; Cathode (`-`) -> `GND` |
| **LED 2** | Blinking Light | `GPIO 27` | **Pin 13** | Anode (`+`) via `220Ω` resistor -> Pin 13; Cathode (`-`) -> `GND` |
| **LED 3** | Brightness Cycle | `GPIO 22` | **Pin 15** | Anode (`+`) via `220Ω` resistor -> Pin 15; Cathode (`-`) -> `GND` |
| **Ground** | Common Ground | `GND` | **Pin 6** | Shared ground rail on breadboard |

### Visual Wiring Diagram

```text
                  Raspberry Pi 40-Pin Header (Top Left)
                       +-----+-----+
                  3.3V | 1   | 2   | 5V
   [Button] --- GPIO 2 | 3   | 4   | 5V
                GPIO 3 | 5   | 6   | GND --------+------------------+
                GPIO 4 | 7   | 8   | GPIO 14     |                  |
                   GND | 9   | 10  | GPIO 15     |                  |
    [LED 1] -- GPIO 17 | 11  | 12  | GPIO 18     |                  |
    [LED 2] -- GPIO 27 | 13  | 14  | GND         |                  |
    [LED 3] -- GPIO 22 | 15  | 16  | GPIO 23     |                  |
                       +-----+-----+             |                  |
                                                 v                  |
  Breadboard Wiring:                     (Common GND Rail)          |
                                                 |                  |
  GPIO 17 (Pin 11) ---[ 220Ω ]---(>| LED 1 )-----+                  |
  GPIO 27 (Pin 13) ---[ 220Ω ]---(>| LED 2 )-----+                  |
  GPIO 22 (Pin 15) ---[ 220Ω ]---(>| LED 3 )-----+                  |
                                                                    |
  GPIO 2  (Pin 3)  ---[ Push Button ]-------------------------------+
```

> **LED Polarity Tip:** Connect the **longer leg** (`+` / Anode) to the resistor/GPIO pin, and the **shorter leg** (`-` / Cathode, next to the flat edge on the plastic rim) to the `GND` rail.

---

## 4. Installation & Setup

1. Update your Raspberry Pi package list and install `gpiozero`:
   ```bash
   sudo apt-get update
   sudo apt-get install -y python3-gpiozero
   ```
2. Place `button_smart_home.py` in your project directory (e.g., `~/SmartHome/`).

---

## 5. How to Run & Operate

1. Navigate to your project folder and run the script:
   ```bash
   cd ~/SmartHome
   python3 button_smart_home.py
   ```
2. **Operation:**
   * **First Press:** Turns all 3 LEDs **ON** (LED 1 stays solid, LED 2 blinks, LED 3 cycles through `25% -> 50% -> 75% -> 100%` brightness).
   * **Second Press:** Turns all 3 LEDs **OFF**.
   * **Exit:** Press `Ctrl + C` in the terminal to stop the program safely.
