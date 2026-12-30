# Machine Learning Color Classifier

**GOAL:** build from scratch a Machine Learning system to classify and predict colors

## How it works

An Arduino UNO R3 measures how much red, green and blue light a sheet of felt reflects. A small neural network running on a PC learns those signatures, recognizes the color live and print in terminal.

```txt
End to end: circuit → firmware → data collection → training → evaluation → real-time inference.
```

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

![diagram-arduino](./assets/diagram-arduino.png)

**IMPORTANT:** Put a small black tube or something similar around the LDR so that the light from the RGB LED itself doesn't interfere with the reading. In my case, I colored a piece of paper with a black marker, leaving only the top part exposed; you should place the paper over the sensor like the roof of a house

## Collect the samples

**IMPORTANT:** You don't necessarily need to collect the samples on your own, you can use my results saved in the `colors.csv` file as examples.

According to script `collector.py`, you first need to set the color name (for example: white), and then the program will wait for you to press 'Enter' to start the data collection. So, before pressing 'Enter', bring the piece of paper close to the LDR (i recommend a distance of 3 to 5 cm) and then press 'Enter'. The program should print the results in the terminal, taking 5 readings per color. You can measure the same color again, but with the paper at a different angle, or a bit further away or closer. The more data you collect, the more accurate the model becomes

## Model evaluation

This script `evaluation.py` checks whether the neural network can recognize colors from readings that were not used in training.

It reads `colors.csv`, converts each reading into proportions of red, green and blue, and splits the data in two: the first 80 samples train the network, and the last 20, from the final collection round, are held out for testing. It then prints the accuracy on each part and a few example predictions with their confidence.

It is not required for live recognition and does not save the model. Use it to evaluate the data and the network settings, for example after collecting new data or changing the number of neurons.

A high score only applies to conditions similar to those during collection: the same colors, material and setup. The split assumes 100 samples in 5 rounds, so adjust the number 20 if your dataset differs.
