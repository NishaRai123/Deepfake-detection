import os
import cv2
import numpy as np
from PIL import Image

def allowed_file(filename, allowed_extensions):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def extract_video_frames(video_path, max_frames=10):
    """
    Extracts max_frames evenly distributed frames from the video.
    Returns list of PIL Images or NumPy arrays.
    """
    frames = []
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return frames

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total_frames <= 0:
        return frames

    # Calculate frame indices to sample
    if total_frames <= max_frames:
        indices = list(range(total_frames))
    else:
        indices = np.linspace(0, total_frames - 1, max_frames, dtype=int).tolist()

    for i in range(total_frames):
        ret, frame = cap.read()
        if not ret:
            break
        if i in indices:
            # Convert BGR (OpenCV) to RGB (standard format)
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frames.append(frame_rgb)
            if len(frames) >= len(indices):
                break

    cap.release()
    return frames

def detect_and_crop_face(image_array):
    """
    Detects faces using OpenCV's Haar Cascade classifier.
    Crops the largest detected face and resizes it to 299x299.
    If no face is detected, returns the center crop of the image resized to 299x299.
    """
    # Load Haar cascade
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    # Check if image needs color conversion
    # Haar Cascade works on grayscale
    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )
    
    h, w, _ = image_array.shape
    
    if len(faces) > 0:
        # Find the largest face by area (w * h)
        largest_face = max(faces, key=lambda f: f[2] * f[3])
        x, y, fw, fh = largest_face
        
        # Add padding around the face crop if possible
        pad_x = int(fw * 0.1)
        pad_y = int(fh * 0.1)
        
        x_start = max(0, x - pad_x)
        y_start = max(0, y - pad_y)
        x_end = min(w, x + fw + pad_x)
        y_end = min(h, y + fh + pad_y)
        
        face_crop = image_array[y_start:y_end, x_start:x_end]
        # Resize to Xception input size
        face_resized = cv2.resize(face_crop, (299, 299), interpolation=cv2.INTER_AREA)
        return face_resized, True, [int(x), int(y), int(fw), int(fh)]
    else:
        # Fallback: Center crop
        crop_size = min(h, w)
        start_x = (w - crop_size) // 2
        start_y = (h - crop_size) // 2
        center_crop = image_array[start_y:start_y+crop_size, start_x:start_x+crop_size]
        center_resized = cv2.resize(center_crop, (299, 299), interpolation=cv2.INTER_AREA)
        return center_resized, False, None
