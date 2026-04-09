# Real-Time Object Tracking

## About
This project is a simple real-time object tracking system using OpenCV.  
The user selects an object in the first frame, and the system tracks it using the webcam.

---

## How it works
At the beginning, the webcam is opened using OpenCV.  
The program captures the first frame and shows it to the user.
The user then selects the object by drawing a bounding box around it.  
After that, the tracker is initialized using that selected area.
From this point, the program keeps reading frames from the webcam and updates the position of the object in each frame.
A rectangle is drawn around the object, and the tracking result is displayed live.

---

## Features
- Select object manually using bounding box  
- Real-time tracking using webcam  
- Draw rectangle around the tracked object  
- Show tracking status (Tracking / Failure)  
- Display FPS 

---


## Why CSRT
Based on trial I choose to select the CSRT tracker because it gives me better accuracy compared to other trackers, especially when the object moves or changes size.

---


## Challenges
At the beginning, I had an issue where the tracker was not working.  
The problem was related to the OpenCV version I installed.
I first used `opencv-python`, but it does not include some trackers like CSRT.  
After switching to `opencv-contrib-python`, the issue was fixed.
Also, in newer OpenCV versions, the tracker is under `cv2.legacy`, so I had to adjust the code accordingly.

---

## Run the project
pip install opencv-contrib-python
py TrackingMain.py
