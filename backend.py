# backend.py
from ultralytics import YOLO
import cv2
import firebase_admin
from firebase_admin import credentials, firestore
import time
import os

# -----------------------
# Firebase Initialization
# -----------------------
cred = credentials.Certificate(r"C:\Users\91942\Downloads\classroom-vacancy-firebase-adminsdk-fbsvc-7f44490571.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# -----------------------
# Load YOLOv8 Model
# -----------------------
model = YOLO("yolov8n.pt")  # small model for speed

# -----------------------
# Track last status
# -----------------------
last_status_dict = {}

# -----------------------
# Update Firestore
# -----------------------
def update_classroom_status(department_name, classroom_name, status):
    key = f"{department_name}_{classroom_name}"
    last_status = last_status_dict.get(key)
    if status != last_status:
        doc_ref = db.collection('departments') \
                    .document(department_name) \
                    .collection('classrooms') \
                    .document(classroom_name)
        doc_ref.set({
            'status': status,
            'name': classroom_name,
            'last_updated': firestore.SERVER_TIMESTAMP
        }, merge=True)
        print(f"{department_name}/{classroom_name} -> {status}")
        last_status_dict[key] = status

# -----------------------
# Process Video
# -----------------------
def process_video(video_path, department_name, classroom_name):
    cap = cv2.VideoCapture(video_path)
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        results = model(frame)
        
        # Count only people (class 0)
        people_count = 0
        for r in results:
            people_count += sum(cls == 0 for cls in r.boxes.cls)
        
        status = "Occupied" if people_count > 0 else "Vacant"
        update_classroom_status(department_name, classroom_name, status)
        
        # Optional: process every 5 seconds
        time.sleep(5)
    
    cap.release()

# -----------------------
# Automatically detect videos
# -----------------------
videos_folder = "videos"  # create a folder named 'videos'
for video_file in os.listdir(videos_folder):
    if video_file.endswith(".mp4"):
        try:
            # Expect filename: <Department>_<Classroom>.mp4
            dept, cls_ext = video_file.split("_")
            cls = cls_ext.replace(".mp4", "")
            full_path = os.path.join(videos_folder, video_file)
            print(f"Processing {full_path} ...")
            process_video(full_path, dept, cls)
        except Exception as e:
            print(f"Error processing {video_file}: {e}")
