import cv2 # this line is to import the OpenCV Library, which is used for computer vision tasks. It provides functions for image and video processing, including tracking objects in videos.

cap = cv2.VideoCapture(0) # this line is to open the camera (webcam) for video capture. The argument '0' indicates that the default camera should be used. If you have multiple cameras, you can specify a different index (e.g., 1, 2, etc.) to access other cameras.

tracker = cv2.legacy.TrackerCSRT_create() # this line here to create the tracker type and I choose the CSRT because I tried Trackers like KCF, MIL, and MOSSE but I see that it Was not better then CSRT is more accurate in tracking .


""" this line is to take a picture from the camera (webcam) 
and the result will be on two values :'success' is a boolean value so if it is True that means the camera is working 
and the the frame was captured successfully and if it is False that means there is an issue with the camera or the frame was not captured successfully.
and the second value 'img' is the actual frame that was captured from the camera.
 It contains the image data that can be processed or displayed. If 'success' is False,'img' may be None or contain invalid data."""
success, img = cap.read() 


bbox = cv2.selectROI("Video", img, False) # this line is to allow the user to select the box that will be tracked in the video.
tracker.init(img, bbox) # this line is to initialize the tracker with the image that was captured and the bounding box that was selected by the user to start tracking the object in the video.

"""this function is to draw a rectangle around the object that is being tracked in the video. It takes two arguments: 'img. which is the image or the frame from the video
and 'bbox' which is the bounding box that defines the area around the object being tracked in the video. the cv2.rectangle is used to draw the rectangle on the image 
and the cv2.putText is used to put the text "Tracking" on the image to indicate that the object is being tracked.
cv2.rectangle(image, point1, point2, color, thickness, lineType) (x,y) is the first point that defines the top-left corner and (x + w),(y + h) is the second point 
that defines the bottom-right corner """

def drawBox(img , bbox):
    x, y, w, h = int(bbox[0]), int(bbox[1]), int(bbox[2]), int(bbox[3])
    cv2.rectangle(img, (x, y), ((x + w), (y + h)), (255, 0, 255), 3, 1)
    cv2.putText(img, "Tracking", (10, 50), cv2.FONT_HERSHEY_PLAIN, 1, (255, 0, 255), 1)




while True: # this is the main loop of the program that continously captures frames from the camera and updates the tracker
    Timer = cv2.getTickCount() # this line is to start a timer to measure the time taken for each frame to be processed. It uses the cv2.getTickCount() function to get the current tick count.
    success, img = cap.read() # this line is to read a new frame from the camera (webcam) and store it in the variable 'img'. The 'success' variable indicates whether the frame was successfully captured or not.

    success, bbox = tracker.update(img) # this line is to update the tracker with the new frame that was captured.
    print(bbox)
 

    if success: # this line is to check if the tracker is working successfully then draw the bounding box 
        drawBox(img , bbox)
    else: # if the tracker is not working successfully then put the text "Tracking Failure" on the image to indicate that the tracking has failed.
        cv2.putText(img, "Tracking Failure", (10, 50), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 255), 1)


    FBS = cv2.getTickFrequency() / (cv2.getTickCount() - Timer) # this line is to calculate the frames per second (FPS) of the video processing. the cv2.getTickFrequency() returns the frequency of the clock in ticks per second, and cv2.getTickCount() returns the current tick count. By dividing the frequency by the difference between the current tick count and the starting tick count, we can calculate the FPS.
    cv2.putText(img, "FPS: " + str(int(FBS)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 1, (255, 0, 255), 1) # this line is to put the caculated FPS on the screen 
    cv2.imshow("Video", img) # this line is to display the video feed with the tracking information 

    if cv2.waitKey(1) & 0xFF == ord('q'): # this line is for the user to exit the program by pressing the 'q' 
        break

