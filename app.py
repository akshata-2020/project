from fastapi import FastAPI
from utils import is_classroom_occupied
from supabase import create_client, Client
import os
import time
import threading

# -------------------------------
# Supabase Credentials
# -------------------------------
SUPABASE_URL = "https://turvagbosgfqbyykgojq.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR1cnZhZ2Jvc2dmcWJ5eWtnb2pxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMDYxNTksImV4cCI6MjA3ODc4MjE1OX0.P_J288DLAPbSog_tNdtVK63LhuRGcNyMX2EG57gVi0s"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# -------------------------------
# FastAPI App
# -------------------------------
app = FastAPI()

# -------------------------------
# Base video folder
# -------------------------------
BASE_PATH = r"C:\Users\hituk\cvapp\backend\videos"

# -------------------------------
# Classroom → Video Mapping
# -------------------------------
CLASSROOM_VIDEOS = {
    f"cs_class{i}": f"{BASE_PATH}\\cs_class{i}.mp4" for i in range(1, 4 + 1)
} | {
    f"it_class{i}": f"{BASE_PATH}\\it_class{i}.mp4" for i in range(1, 4 + 1)
} | {
    f"ee_class{i}": f"{BASE_PATH}\\ee_class{i}.mp4" for i in range(1, 4 + 1)
} | {
    f"me_class{i}": f"{BASE_PATH}\\me_class{i}.mp4" for i in range(1, 4 + 1)
} | {
    f"ce_class{i}": f"{BASE_PATH}\\ce_class{i}.mp4" for i in range(1, 4 + 1)
} | {
    f"ec_class{i}": f"{BASE_PATH}\\ec_class{i}.mp4" for i in range(1, 4 + 1)
}

# -------------------------------
# Update Classroom Status
# -------------------------------
def update_classroom_status(classroom_name):
    video_path = CLASSROOM_VIDEOS[classroom_name]

    print(f"\n[INFO] Processing {classroom_name}")
    print("Path:", video_path)
    print("Exists:", os.path.exists(video_path))

    status = is_classroom_occupied(video_path)

    # Update in Supabase
    response = (
        supabase
        .from_("classrooms")
        .update({"status": status})
        .eq("name", classroom_name)
        .execute()
    )

    print(f"[UPDATE] {classroom_name} → {status}")
    return status

# -------------------------------
# API Route to Manually Update All
# -------------------------------
@app.get("/update_all")
def update_all_classrooms():
    for classroom in CLASSROOM_VIDEOS:
        update_classroom_status(classroom)
    return {"message": "All classrooms updated successfully"}

# -------------------------------
# Continuous Auto Updater
# -------------------------------
def continuous_update():
    while True:
        print("\n[LOOP] Updating all classrooms...")
        for classroom_name in CLASSROOM_VIDEOS:
            update_classroom_status(classroom_name)
        time.sleep(10)

# -------------------------------
# Start Background Thread + Server
# -------------------------------
if __name__ == "__main__":
    threading.Thread(target=continuous_update, daemon=True).start()

    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
