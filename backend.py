from ultralytics import YOLO
import cv2
import firebase_admin
from firebase_admin import credentials, firestore
import time
import os

# Firebase initialization
cred = credentials.Certificate(r"C:\Users\91942\Downloads\classroom-vacancy-firebase-adminsdk-fbsvc-7f44490571.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Update Firestore status
def update_classroom_status(department_name, classroom_name, status):
    doc_ref = db.collection('departments') \
                .document(department_name) \
                .collection('classrooms') \
                .document(classroom_name)
    doc_ref.set({'status': status}, merge=True)
    print(f"{department_name}/{classroom_name} -> {status}")

# Process recorded video for a classroom
def process_video(video_path, department_name, classroom_name):
    cap = cv2.VideoCapture(video_path)
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        results = model(frame)
        # Count detected people
        people_count = sum(len(r.boxes) for r in results)
        status = "Occupied" if people_count > 0 else "Vacant"
        update_classroom_status(department_name, classroom_name, status)
        time.sleep(5)  # optional: update every 5 seconds
    cap.release()

# Example: automatically process all classrooms
videos_folder = "videos"  # make sure all videos are here: e.g., aids_classroom1.mp4
departments = {
    "AIDS": ["classroom1", "classroom2", "classroom3", "classroom4"],
    "IT": ["classroom1", "classroom2", "classroom3", "classroom4"]
}

for dept, classrooms in departments.items():
    for cls in classrooms:
        # Assume video filename format: <dept>_<classroom>.mp4 e.g., AIDS_classroom1.mp4
        video_file = os.path.join(videos_folder, f"classroom1.mp4")
        if os.path.exists(video_file):
            print(f"Processing {video_file} ...")
            process_video(video_file, dept, cls)
        else:
            print(f"Video not found: {video_file}")
