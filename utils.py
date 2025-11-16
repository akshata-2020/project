import cv2
import os

def is_classroom_occupied(video_path, threshold=1500):
    """
    Motion detection using multiple frame checks.
    Returns: 'occupied' or 'vacant'
    """

    print("\n================ DEBUG ================")
    print("Video Path:", video_path)
    print("Absolute Path:", os.path.abspath(video_path))
    print("Exists:", os.path.exists(video_path))

    if not os.path.exists(video_path):
        print("[ERROR] Video file NOT FOUND!")
        print("=======================================\n")
        return "vacant"

    cap = cv2.VideoCapture(video_path)
    print("Opened:", cap.isOpened())

    if not cap.isOpened():
        print("[ERROR] Unable to open video!")
        print("=======================================\n")
        return "vacant"

    ret, frame1 = cap.read()
    ret2, frame2 = cap.read()
    print("Frame1 Read:", ret, "| Frame2 Read:", ret2)

    if not ret or not ret2:
        print("[ERROR] Unable to read video frames!")
        print("=======================================\n")
        cap.release()
        return "vacant"

    motion_detected = False
    checks = 0

    # Check 30 frame pairs
    while checks < 30 and ret and ret2:

        diff = cv2.absdiff(frame1, frame2)
        gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        _, thresh = cv2.threshold(blur, 20, 255, cv2.THRESH_BINARY)
        dilated = cv2.dilate(thresh, None, iterations=3)
        contours, _ = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            if cv2.contourArea(contour) > threshold:
                motion_detected = True
                break

        if motion_detected:
            break

        frame1 = frame2
        ret2, frame2 = cap.read()
        checks += 1

    cap.release()

    print("MOTION DETECTED:", motion_detected)
    print("=======================================\n")

    return "occupied" if motion_detected else "vacant"
