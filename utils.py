import cv2

def is_classroom_occupied(video_path, threshold=5000):
    """
    Simple motion detection to detect occupancy.
    Returns 'occupied' or 'vacant'
    """
    cap = cv2.VideoCapture(video_path)
    ret, frame1 = cap.read()
    ret, frame2 = cap.read()

    if not ret:
        cap.release()
        return "vacant"

    motion_detected = False

    while cap.isOpened():
        diff = cv2.absdiff(frame1, frame2)
        gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5,5), 0)
        _, thresh = cv2.threshold(blur, 20, 255, cv2.THRESH_BINARY)
        dilated = cv2.dilate(thresh, None, iterations=3)
        contours, _ = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            if cv2.contourArea(contour) > threshold:
                motion_detected = True
                break
        break  # only first frame pair for faster demo

    cap.release()
    return "occupied" if motion_detected else "vacant"
