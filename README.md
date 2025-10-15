# real-time-object-tracker
Real-time object detection &amp; tracking system using OpenCV. Implements computer vision algorithms for autonomous systems, robotics &amp; surveillance. Optimized for 30+ FPS performance.
# Real-Time Object Tracker

A computer vision application for tracking colored objects (such as tennis balls) in real-time using OpenCV and Python.

## Features

- Real-time tracking: Track objects using webcam feed
- Color-based detection: Uses HSV color space for robust detection
- Motion trail: Visualizes object movement path
- Noise filtering: Morphological operations for cleaner detection
- Interactive controls: Clear trail or exit with keyboard shortcuts
- Position display: Shows real-time coordinates of tracked object

## Demo

The tracker detects objects based on color (default: yellow for tennis balls) and displays:
- Green circle around the detected object
- Red motion trail showing the path
- Real-time position coordinates

## Requirements

- Python 3.7 or higher
- Webcam or camera device

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/real-time-object-tracker.git
cd real-time-object-tracker
```

2. **Create a virtual environment (recommended)**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the tracker with default settings (tracks yellow objects):

```bash
python tracker.py
```

### Keyboard Controls

- `q` - Quit the application
- `c` - Clear the motion trail

### Customizing Color Detection

To track objects of different colors, modify the HSV values in `tracker.py`:

```python
tracker = ObjectTracker(
    lower_hsv=np.array([20, 100, 100]),  # Lower HSV bound
    upper_hsv=np.array([50, 255, 255]),  # Upper HSV bound
    camera_index=0                        # Camera device index
)
```

#### Common HSV Ranges

| Color  | Lower HSV | Upper HSV |
|--------|-----------|-----------|
| Yellow | [20, 100, 100] | [50, 255, 255] |
| Blue   | [100, 50, 50] | [130, 255, 255] |
| Red    | [0, 100, 100] | [10, 255, 255] |
| Green  | [40, 50, 50] | [80, 255, 255] |

### Using Different Camera

If you have multiple cameras, specify the camera index:

```python
tracker = ObjectTracker(camera_index=1)  # Use second camera
```

## Project Structure

```
real-time-object-tracker/
│
├── tracker.py           # Main application code
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
├── LICENSE             # License file
├── .gitignore          # Git ignore rules
└── examples/           # Example images/videos (optional)
```

## How It Works

1. **Color Detection**: Converts camera frames to HSV color space for better color detection
2. **Masking**: Creates a binary mask of pixels within the specified color range
3. **Noise Reduction**: Applies morphological operations (opening and closing) to remove noise
4. **Contour Detection**: Finds contours in the mask and selects the largest one
5. **Position Calculation**: Calculates the center of the detected object using moments
6. **Visualization**: Draws the detection circle and motion trail on the frame

## Troubleshooting

### Camera Not Opening
- Ensure no other application is using the webcam
- Try different camera indices (0, 1, 2, etc.)
- Check camera permissions on your system

### Poor Detection
- Adjust HSV values for your specific lighting conditions
- Ensure good lighting and contrast
- Modify the minimum contour area in `detect_object()` method

### Performance Issues
- Reduce the trail length: `self.max_trail_length = 20`
- Lower the camera resolution
- Close other resource-intensive applications

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Multi-object tracking
- [ ] Recording and playback functionality
- [ ] GUI for adjusting HSV values in real-time
- [ ] Object speed and direction calculation
- [ ] Support for different tracking algorithms (KCF, CSRT, etc.)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [OpenCV](https://opencv.org/)
- Inspired by computer vision tutorials and color tracking examples

## Contact

Project Link: https://github.com/Fahad-200/real-time-object-tracker

---

⭐ If you found this project helpful, please consider giving it a star!
