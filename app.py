import streamlit as st
import pandas as pd
import face_recognition
import numpy as np
from datetime import datetime
import os

st.set_page_config(page_title="AI Attendance System", layout="wide")

st.title("📸 AI Attendance System")

# -------------------------------

# Load student images & encodings

# -------------------------------

known_encodings = []
known_names = []

students_folder = "students"

if os.path.exists(students_folder):
for file in os.listdir(students_folder):
if file.endswith((".jpg", ".png")):
path = os.path.join(students_folder, file)
name = os.path.splitext(file)[0]

```
        try:
            image = face_recognition.load_image_file(path)
            encoding = face_recognition.face_encodings(image)[0]

            known_encodings.append(encoding)
            known_names.append(name)

        except:
            st.warning(f"⚠️ Could not process {file}")
```

else:
st.error("❌ 'students' folder not found")

# -------------------------------

# Attendance function

# -------------------------------

def mark_attendance(name):
file = "attendance.csv"

```
if not os.path.exists(file):
    df = pd.DataFrame(columns=["Name", "Date", "Time"])
else:
    df = pd.read_csv(file)

now = datetime.now()
date = now.strftime("%Y-%m-%d")
time = now.strftime("%H:%M:%S")

# Avoid duplicate entry same day
if not ((df["Name"] == name) & (df["Date"] == date)).any():
    new_row = pd.DataFrame([[name, date, time]], columns=["Name", "Date", "Time"])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(file, index=False)
```

# -------------------------------

# Upload image

# -------------------------------

uploaded_file = st.file_uploader("📤 Upload Classroom Image", type=["jpg", "png"])

if uploaded_file is not None:
image = face_recognition.load_image_file(uploaded_file)

```
face_locations = face_recognition.face_locations(image)
face_encodings = face_recognition.face_encodings(image, face_locations)

st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

st.subheader("📋 Detected Students")

detected = []

for face_encoding in face_encodings:
    if len(known_encodings) == 0:
        break

    matches = face_recognition.compare_faces(known_encodings, face_encoding)
    face_distances = face_recognition.face_distance(known_encodings, face_encoding)

    best_match_index = np.argmin(face_distances)

    if matches[best_match_index]:
        name = known_names[best_match_index]
        detected.append(name)
        mark_attendance(name)

if detected:
    for name in set(detected):
        st.success(f"✅ {name} marked present")
else:
    st.error("❌ No known faces detected")
```

# -------------------------------

# Show attendance

# -------------------------------

st.subheader("📊 Attendance Records")

if os.path.exists("attendance.csv"):
df = pd.read_csv("attendance.csv")
st.dataframe(df)

```
st.download_button(
    "⬇️ Download Attendance",
    df.to_csv(index=False),
    "attendance.csv",
    "text/csv"
)
```

else:
st.info("No attendance recorded yet")
