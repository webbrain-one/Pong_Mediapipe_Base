# Pong MediaPipe Game

Hand-tracking powered Pong game using MediaPipe, OpenCV and Pygame.

## Features
- Play Pong using hand gestures tracked via webcam
- AI opponent when no hands detected or webcam not available
- Responsive paddle movement based on hand position

## Requirements
- Python 3.6+
- opencv-python
- mediapipe
- pygame
- numpy
- Webcam access (for hand tracking)

## Installation
1. Install required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage
Run the game:
```
python pong_mediapipe.py
```

Controls:
- Left paddle: Move your left hand up/down in the left side of the screen
- Right paddle: Move your right hand up/down in the right side of the screen
- Press ESC to quit

## License
MIT - see LICENSE.txt
