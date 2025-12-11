# Turtle Sine Wave Art

A Python program that creates a beautiful sine wave pattern using the Turtle graphics library.

## Description

This program generates an animated visualization of a sine wave by plotting points that follow a mathematical sine function. The result is a cyan-colored wave pattern drawn on a black background, creating a visually appealing mathematical art piece.

## Requirements

- Python 3.x
- turtle module (built-in with Python)
- math module (built-in with Python)

## Installation

No additional installation required. The turtle and math modules come pre-installed with Python.

## Usage

Run the program using Python:

```bash
python main.py
```

## How It Works

1. Creates a turtle graphics window with a black background
2. Sets the turtle color to cyan and maximum drawing speed
3. Iterates through 360 steps
4. For each step, calculates a position based on:
   - X-coordinate: `sin(i/10) * 100` (creates the wave amplitude)
   - Y-coordinate: `i - 180` (creates vertical progression)
5. Draws a small dot at each calculated position
6. Results in a smooth sine wave pattern flowing from top to bottom

## Result

The program produces a cyan sine wave pattern against a black background. The wave oscillates horizontally while progressing vertically, creating an elegant mathematical visualization that demonstrates the relationship between trigonometric functions and visual patterns.

![Sine Wave Output](result.png)

The output shows:

- A continuous sine wave pattern
- Amplitude of approximately 100 pixels on each side
- 360 dots creating a smooth curve
- Vertical span from -180 to 180 pixels

## Customization

You can modify the following parameters in the code:

- `t.color("cyan")` - Change the wave color
- `screen.bgcolor("black")` - Change the background color
- `range(360)` - Adjust the number of dots/length of the wave
- `i/10` - Modify the wave frequency
- `*100` - Change the wave amplitude
- `t.dot(3)` - Adjust the dot size

## License

Free to use and modify.
