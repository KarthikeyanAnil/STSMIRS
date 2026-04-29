# STSMIRS AI/ML Pipeline — Walkthrough

The STSMIRS AI/ML pipeline is now fully implemented. We've bridged the gap between the camera connection (StreamReader) and the final Display Engine by building out the core intelligence.

## 🚀 What Was Built

### 1. Zone Manager ([src/zone_manager.py](file:///Users/karthikeyananil/Downloads/Context%20files/fight-detection-ai/src/zone_manager.py))
- Reads the custom polygons drawn via the [tools/zone_drawer.py](file:///Users/karthikeyananil/Downloads/Context%20files/fight-detection-ai/tools/zone_drawer.py) GUI.
- Uses OpenCV `pointPolygonTest` to detect when tracked people enter Normal or Restricted zones.
- Continuously tags people with their current `zone_id`.

### 2. Scoring Engine ([src/scoring_engine.py](file:///Users/karthikeyananil/Downloads/Context%20files/fight-detection-ai/src/scoring_engine.py))
- Maintains a persistent `Health Score` (starts 100) and `Crime Score` (starts 0).
- Dynamically applies penalties when actions happen (e.g. Falls = -30 Health, Fighting = +40 Crime).
- Triggers Blockchain Emergency conditions if thresholds are breached (e.g. Crime > 70).

### 3. Face Recognizer ([src/face_recognizer.py](file:///Users/karthikeyananil/Downloads/Context%20files/fight-detection-ai/src/face_recognizer.py))
- Designed to replace generic `T-001` tracking IDs with actual team member names.
- Scans `project_videos/faces/` at startup to learn encodings.
- Sub-samples the tracking box and periodically compares faces to the known database.
- *Note: Fails gracefully if the `face_recognition` library is not installed.*

### 4. Action Detector (LSTM) (`src/action_detector.py`)
- The brain for complex events. Uses an 8-dimension feature vector: Normalized Bounding Box Center (X, Y), Width, Height, Aspect Ratio, Normalized Velocity (X, Y), and Area.
- Accumulates these features into a 30-frame sliding window buffer per person.
- Runs the 30-frame sequence through a PyTorch LSTM to classify: Walking, Running, Loitering, Falling, Lying Still, Fighting.

### 5. Training Scripts
- **`tools/extract_training_data.py`** — Runs over raw videos in `project_videos/activities/`, performing YOLO detection/tracking and automatically saving the 8-dim features into formatted `.npy` chunks.
- **`src/train_lstm.py`** — The PyTorch pipeline that loads those `.npy` files and trains the actual `LSTMClassifier` weights, saving the best version to `models/lstm_classifier.pth`.

### 6. Main Pipeline & Event Trigger (`src/main.py` & `src/event_trigger.py`)
- **Event Trigger** acts as the filter: catching raw detections from the AI and zones, applying confidence thresholds and cooldown limits, routing them through the Scoring Engine, and outputting the exact requested JSON format.
- **Main.py** is the conductor that runs the infinite `while True` loop pulling frames, running tracking, updating zones, predicting actions, triggering events, and rendering it all to the screen.

---

## 💻 How to Verify

### Step 1: Automated Unit Tests
Because your Mac Python environment might not have all the libraries (like OpenCV or PyTorch) installed correctly in the global namespace, I wrote two tests that verify the logic independently of the live camera feed:

1. Test the Zone Geometry & Logic:
```bash
python3 src/test_session6.py
```

2. Test the LSTM Buffer and Event JSON format:
```bash
python3 src/test_session_ml.py
```

### Step 2: The Real Deal (Live Pipeline)
To see the system actually work, start the main pipeline. 
> *Ensure your Python environment with `ultralytics`, `torch`, and `opencv-python` is activated before running.*

By default, it uses the URL in `config.json` (IP Webcam):
```bash
python3 src/main.py
```

If the camera url doesn't connect, you can force it to use your laptop webcam:
```bash
python3 src/main.py --source 0
```

1. Walk in front of the camera (you should get a bounding box and ID).
2. The HUD should update dynamically.
3. Try pressing **`a`** (test alert popup) or **`e`** (test full blockchain emergency trigger).
