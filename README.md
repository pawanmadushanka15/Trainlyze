# Face Recognition Attendance System

A Python-based face recognition attendance system using OpenCV and `face_recognition`. It detects and recognizes faces from a live webcam feed and automatically logs attendance with timestamps to a CSV file.

## Features

- **Real-time Face Detection & Recognition**: Captures video from the webcam and matches faces against known images in `ImageAttendance/`.
- **Automatic Attendance Logging**: Records recognized names and timestamps into `attendance.csv` (avoiding duplicate entries).
- **Visual Feedback**:
  - **Green box** with the person's name for recognized faces.
  - **Red box** labeled `Unknown` for unrecognized faces.

## Project Structure

- `AttendaceProject.py` — Main webcam-based attendance system.
- `Basic.py` — Simple two-image face comparison test (`elontrain.jpg` vs `bill.jpg`).
- `ImageAttendance/` — Folder containing reference images of known people (filename is used as the person's name).
- `attendance.csv` — Output CSV file where attendance records are saved.
- `screenshots/` — Demo screenshots of the running application.

## Prerequisites

Install the required Python packages:

```bash
pip install opencv-python numpy face_recognition
```

## How to Run

### 1. Run the Attendance System (Webcam)
```bash
python AttendaceProject.py
```
- Press **`q`** in the webcam window to quit.

### 2. Run the Basic Image Comparison Test
```bash
python Basic.py
```
- Press any key in the image window to close it.

## Screenshots

### Recognized Face (`ELONTRAIN`)
![Recognized Elon](screenshots/recognized_elon.jpg)

### Recognized Face (`BILL`)
![Recognized Bill](screenshots/recognized_bill.jpg)

### Unknown Face (`Unknown`)
![Unknown Face](screenshots/unknown_face.jpg)
