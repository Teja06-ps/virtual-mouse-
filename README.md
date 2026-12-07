# 🖱️ Virtual Mouse: Control Your Cursor with Your Hand

A touchless mouse that turns your webcam into a pointing device. Move your
hand, pinch to click, and scroll, with no physical mouse needed.


## What it does

- **Moves the cursor** by tracking your hand in real time
- **Clicks** using ‹describe the gesture, e.g. thumb + index pinch›
- **Scrolls** using ‹describe the gesture›
- Detects **21 hand landmarks** per frame with MediaPipe

## How it works

1. OpenCV captures webcam frames.
2. MediaPipe detects the hand and returns 21 landmark points.
3. The program measures ‹distances / finger states / angles› between landmarks
   to decide which gesture you're making.
4. ‹Library, e.g. PyAutoGUI or pynput› turns that gesture into a cursor move,
   click, or scroll.

## Tech stack

Python · OpenCV · MediaPipe · ‹cursor-control library›

## Run it

```bash
git clone https://github.com/‹your-username›/‹repo-name›.git
cd ‹repo-name›
pip install -r requirements.txt
python ‹main_file›.py
```

Needs a webcam and good lighting. Tested on ‹Windows / macOS / Linux›,
Python ‹version›.

## Gestures

| Gesture | Action |
|---|---|
| Two fingers up and move  | Move cursor |
| index finger down | Left click |
| Two fingers up  | Scroll |

## Accuracy

About 95% gesture recognition accuracy, measured by ‹how you tested: number of
trials, lighting, distance from camera›.

## Limitations

- ‹e.g. struggles in low light›
- ‹e.g. one hand only›
- ‹e.g. cursor jitter at far distances›

## What I'd build next

- ‹e.g. custom gestures, drag-and-drop, multi-hand support›

## Author

Sai Tejaswini · [LinkedIn](https://www.linkedin.com/in/darapureddy-saitejaswini-569303402) · saitejashwinidarapureddy@gmail.com
