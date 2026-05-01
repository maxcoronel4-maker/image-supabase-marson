import cv2
from supabase import create_client
from datetime import datetime
import os
from dotenv import load_dotenv

# ==============================
# 🔐 LOAD ENV VARIABLES
# ==============================
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("❌ Supabase environment variables not set!")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ==============================
# 📁 LOCAL FOLDER SETUP
# ==============================
SAVE_FOLDER = "image_captures"

if not os.path.exists(SAVE_FOLDER):
    os.makedirs(SAVE_FOLDER)

# ==============================
# 📸 OPEN CAMERA
# ==============================
cap = cv2.VideoCapture(0)

print("Press 'S' to capture | 'Q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Camera not working")
        break

    cv2.imshow("Camera", frame)
    key = cv2.waitKey(1) & 0xFF

    # ==============================
    # 📸 CAPTURE IMAGE
    # ==============================
    if key == ord('s'):
        # ✅ 12-hour format with AM/PM
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        filename = f"{timestamp}.jpg"

        filepath = os.path.join(SAVE_FOLDER, filename)

        # Save locally
        cv2.imwrite(filepath, frame)
        print(f"📸 Saved locally: {filepath}")

        # ==============================
        # ☁️ UPLOAD TO SUPABASE
        # ==============================
        try:
            with open(filepath, "rb") as f:
                supabase.storage.from_("images").upload(filename, f)

            image_url = f"{SUPABASE_URL}/storage/v1/object/public/images/{filename}"

            # Optional: save to database
            supabase.table("detections").insert({
                "image_url": image_url,
                "created_at": datetime.now().isoformat()
            }).execute()

            print("✅ Uploaded to Supabase!")

        except Exception as e:
            print("❌ Upload failed:", e)

    # ==============================
    # ❌ QUIT
    # ==============================
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()