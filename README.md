# Machine Learning Color Classifier

**GOAL:** build from scratch a Machine Learning system to classify and predict colors

**IMPORTANT:** You don't necessarily need to collect the samples on your own, you can use my results saved in the `colors.csv` file as examples.

## How it works

An Arduino UNO R3 measures how much red, green and blue light a sheet of felt reflects. A small neural network running on a PC learns those signatures, recognizes the color live and print in terminal.

```txt
End to end: circuit → firmware → data collection → training → evaluation → real-time inference.
```

## I just want to use and test it.

## I want to build it from scratch: from the circuit to training the neural network

### Prerequisites

- Arduino IDE
- Python 3.13 and [uv](https://docs.astral.sh/uv/)
- Computer for collection and training work elsewhere after changing the serial port
- Basic eletronics

### Hardware

#### Components

| Qty | Part                                                  |
| --- | ----------------------------------------------------- |
| 1   | Arduino UNO R3 (ELEGOO) + USB cable                   |
| 1   | Breadboard and jumper wires                           |
| 1   | RGB LED, common cathode                               |
| 1   | LDR (photoresistor)                                   |
| 3   | 220 Ω resistors                                       |
| 1   | 10 kΩ resistor                                        |
| 4   | Matte felt sheets, A4, 1 mm (white, red, green, blue) |
| 1   | Black paper tube (light shield for the LDR)           |

#### Wiring

```
D11 ──[220Ω]── LED red
D10 ──[220Ω]── LED green
D9  ──[220Ω]── LED blue
GND ────────── LED common (longest leg)

5V ──[LDR]──┬──[10kΩ]── GND
            │
            A0
```
