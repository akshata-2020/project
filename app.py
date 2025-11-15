from fastapi import FastAPI
from utils import is_classroom_occupied
from supabase import create_client, Client
import os
import time

# Supabase credentials
SUPABASE_URL = "https://turvagbosgfqbyykgojq.supabase.co"from fastapi import FastAPI
from utils import is_classroom_occupied
from supabase import create_client, Client
import os
import time

# Supabase credentials
SUPABASE_URL = "https://turvagbosgfqbyykgojq.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR1cnZhZ2Jvc2dmcWJ5eWtnb2pxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMDYxNTksImV4cCI6MjA3ODc4MjE1OX0.P_J288DLAPbSog_tNdtVK63LhuRGcNyMX2EG57gVi0s"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()

# Map of departments and classrooms to video files
CLASSROOM_VIDEOS = {
    "cs_class1": "videos/cs_class1.mp4",
    "cs_class2": "videos/cs_class2.mp4",
    "cs_class3": "videos/cs_class3.mp4",
    "cs_class4": "videos/cs_class4.mp4",
    
    "it_class1": "videos/it_class1.mp4",
    "it_class2": "videos/it_class2.mp4",
    "it_class3": "videos/it_class3.mp4",
    "it_class4": "videos/it_class4.mp4",
    
    "ee_class1": "videos/ee_class1.mp4",
    "ee_class2": "videos/ee_class2.mp4",
    "ee_class3": "videos/ee_class3.mp4",
    "ee_class4": "videos/ee_class4.mp4",
    
    "me_class1": "videos/me_class1.mp4",
    "me_class2": "videos/me_class2.mp4",
    "me_class3": "videos/me_class3.mp4",
    "me_class4": "videos/me_class4.mp4",
    
    "ce_class1": "videos/ce_class1.mp4",
    "ce_class2": "videos/ce_class2.mp4",
    "ce_class3": "videos/ce_class3.mp4",
    "ce_class4": "videos/ce_class4.mp4",
    
    "ec_class1": "videos/ec_class1.mp4",
    "ec_class2": "videos/ec_class2.mp4",
    "ec_class3": "videos/ec_class3.mp4",
    "ec_class4": "videos/ec_class4.mp4",
}


def update_classroom_status(classroom_name):
    video_path = CLASSROOM_VIDEOS[classroom_name]
    status = is_classroom_occupied(video_path)
    # Update Supabase
    response = (
    supabase
    .from_("classrooms")
    .update({"status": status})
    .eq("name", classroom_name)
    .execute()
)

    print(f"{classroom_name} updated to {status}")
    return status

@app.get("/update_all")
def update_all_classrooms():
    for classroom in CLASSROOM_VIDEOS.keys():
        update_classroom_status(classroom)
    return {"message": "All classrooms updated"}

# Background loop to update every 10 seconds
def run_continuous_update():
    while True:
        for classroom in CLASSROOM_VIDEOS.keys():
            update_classroom_status(classroom)
        time.sleep(10)  # adjust for faster or slower updates

if __name__ == "__main__":
    import threading
    threading.Thread(target=run_continuous_update, daemon=True).start()
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR1cnZhZ2Jvc2dmcWJ5eWtnb2pxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMDYxNTksImV4cCI6MjA3ODc4MjE1OX0.P_J288DLAPbSog_tNdtVK63LhuRGcNyMX2EG57gVi0s"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()

# Map of departments and classrooms to video files
CLASSROOM_VIDEOS = {
    "cs_class1": "videos/cs_class1.mp4",
    "cs_class2": "videos/cs_class2.mp4",
    "cs_class3": "videos/cs_class3.mp4",
    "cs_class4": "videos/cs_class4.mp4",
    
    "it_class1": "videos/it_class1.mp4",
    "it_class2": "videos/it_class2.mp4",
    "it_class3": "videos/it_class3.mp4",
    "it_class4": "videos/it_class4.mp4",
    
    "ee_class1": "videos/ee_class1.mp4",
    "ee_class2": "videos/ee_class2.mp4",
    "ee_class3": "videos/ee_class3.mp4",
    "ee_class4": "videos/ee_class4.mp4",
    
    "me_class1": "videos/me_class1.mp4",
    "me_class2": "videos/me_class2.mp4",
    "me_class3": "videos/me_class3.mp4",
    "me_class4": "videos/me_class4.mp4",
    
    "ce_class1": "videos/ce_class1.mp4",
    "ce_class2": "videos/ce_class2.mp4",
    "ce_class3": "videos/ce_class3.mp4",
    "ce_class4": "videos/ce_class4.mp4",
    
    "ec_class1": "videos/ec_class1.mp4",
    "ec_class2": "videos/ec_class2.mp4",
    "ec_class3": "videos/ec_class3.mp4",
    "ec_class4": "videos/ec_class4.mp4",
}


def update_classroom_status(classroom_name):
    video_path = CLASSROOM_VIDEOS[classroom_name]
    status = is_classroom_occupied(video_path)
    # Update Supabase
    response = supabase.from("classrooms").update({"status": status}).eq("name", classroom_name).execute()
    print(f"{classroom_name} updated to {status}")
    return status

@app.get("/update_all")
def update_all_classrooms():
    for classroom in CLASSROOM_VIDEOS.keys():
        update_classroom_status(classroom)
    return {"message": "All classrooms updated"}

# Background loop to update every 10 seconds
def run_continuous_update():
    while True:
        for classroom in CLASSROOM_VIDEOS.keys():
            update_classroom_status(classroom)
        time.sleep(10)  # adjust for faster or slower updates

if __name__ == "__main__":
    import threading
    threading.Thread(target=run_continuous_update, daemon=True).start()
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

