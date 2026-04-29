# STSMIRS Project: ML Developer Handover Guide

Hello! Welcome to the ML development phase of the STSMIRS (Smart Tourist Safety Monitoring & Incident Response System) project. 

This document is designed to give you (and your AI assistant) all the context needed to pick up where we left off, and what needs to be implemented next.

## 📌 1. Project Context So Far (What is Already Built)
We are building a real-time AI system that monitors live video feeds to ensure tourist safety. 
- **Tech Stack:** Python 3.9+, YOLOv8, ByteTrack, OpenCV.
- **Completed Modules (Sessions 1-5):**
  1. **Stream Reader:** Connects to an Android phone's IP Webcam stream over Wi-Fi.
  2. **Detector & Tracker:** Runs YOLOv8 to find people and ByteTrack to assign tracking IDs (e.g., "T-001").
  3. **Display Engine:** Draws bounding boxes, IDs, trajectories, and a "Hacker HUD" interface on the OpenCV window.
  4. **Zone Drawer (`tools/zone_drawer.py`):** A GUI that lets us click and draw virtual polygons (Normal/Restricted zones) on the floor, saving them to `zones_config.json`.

All the code is structured modularly in the `d:\fight-detection-ai\src\` folder. The main configuration lives in `d:\fight-detection-ai\config.json`.

---

## 🎯 2. Your Mission (Remaining AI Modules)
Your objective is to build out the remaining ML features. To respect AI token/processing limits, we highly recommend splitting this into **3 distinct AI sessions**:

### 🔹 Session A: Zone Manager & Scoring Engine
- **Task:** Create `src/zone_manager.py`. Load the polygons from `zones_config.json`.
- **Logic:** For every tracked person (bounding box bottom-center point), check if they are inside a "Restricted" zone (point-in-polygon test).
- **Scoring:** If they enter a restricted zone, instantly decrease their project "Health Score" or increase their "Crime Score".

### 🔹 Session B: Face Recognition Integration
- **Task:** Integrate the `face_recognition` library to identify the 4 enrolled team members.
- **Logic:** Instead of just displaying generic IDs like "T-001", the system should periodically check the faces against a known database (stored in `project_videos/faces/`) and update the bounding box label to the actual person's name once recognized.

### 🔹 Session C: LSTM Action Detection
- **Task:** Implement the time-series model.
- **Logic:** Extract 30 consecutive frames of keypoints/bounding box data per tracked person. Feed this into an LSTM (or similar temporal model) to detect actions like *Falling, Fainting, Lying Still, or Fighting*.
- **Alert:** If confidence > 0.85, trigger an Event JSON payload.

---

## 🤖 3. Instructions for the AI Assistant
_Dear AI Assistant working with the ML Team Member:_
1. Please read the existing codebase in `d:\fight-detection-ai\src\` to understand the current variable formatting (like the tracker dictionaries).
2. Write the code for the above modules and integrate them into `detector.py` or the main pipeline loop. 
3. Ensure you save all new script files directly into `d:\fight-detection-ai\src\`.
4. Take this step-by-step to ensure high-quality, bug-free implementation.
