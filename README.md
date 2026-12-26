# spiral-spectrum

Extracts an outward spiral pixel gradient from an image.

## What it does
`spiral-spectrum` loads a target color image, traces an Archimedean spiral starting precisely from the center and expanding outward, and extracts the exact pixel sequence along that path. It then stretches this sequence horizontally into a continuous linear gradient profile image.

## Requirements
- Python 3.x
- NumPy
- OpenCV (Headless)

## How to run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute the script:
   ```bash
   python main.py
   ```

The script automatically generates a synthetic test pattern (`input_target.png`) and outputs the final unrolled color gradient profile as `spiral_gradient.png`. Completely headless and safe for server environments.