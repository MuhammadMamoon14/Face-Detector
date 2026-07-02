# Face track 🎥

A simple real-time face detection app built with Python and OpenCV.
It opens your webcam, draws a box around every detected face, and lets
you capture (save) snapshots to your computer with a single key press.

## Features
- Real-time face track using OpenCV's Haar Cascade classifier
- Live rectangle drawn around each detected face
- Live face count displayed on screen
- Capture (save) the current frame as a `.jpg` image
- Saved images are timestamped and stored in the `captures/` folder

## Requirements
- Python 3.8+
- A webcam

## Installation

```bash
# 1. Clone or download this project folder
cd face_track

# 2. (Optional but recommended) create a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

Run the script from the project folder:

```bash
python face_track.py
```

A window will open showing your webcam feed with a green box around
any detected face(s).

### Controls
| Key           | Action                          |
|---------------|----------------------------------|
| `C` or `SPACE`| Capture and save the current frame |
| `Q` or `ESC`  | Quit the application             |

Captured images are saved in the `captures/` folder with filenames like
`capture_20260702_143210.jpg`.

## How it works
The app uses OpenCV's pretrained **Haar Cascade** classifier
(`haarcascade_frontalface_default.xml`) to detect frontal faces in each
video frame. Detected face coordinates are used to draw a bounding box
on the live feed. Pressing the capture key writes the current frame
(including the drawn box) to disk using `cv2.imwrite`.

## Project Structure
```
face_track/
├── face_track.py     # Main application
├── requirements.txt     # Python dependencies
├── captures/             # Saved snapshots (created automatically)
├── README.md
└── LICENSE
```

## About Me

**Muhammad Mamoon**
Creator and developer of this Face Detector project.

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE)
file for details.

© 2026 Muhammad Mamoon
