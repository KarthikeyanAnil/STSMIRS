# STSMIRS — Smart Tourist Safety Monitoring & Incident Response System
## Complete System Implementation Brief — For Practical Live Demonstration

> **University:** Lovely Professional University | **Type:** Capstone Project-1

---

## 1. Full System Overview

STSMIRS is a live, real-time tourist safety system combining three pillars:

| Pillar | Description |
|--------|-------------|
| **Pillar 1 — AI Detection** | Python on PC: receives live video stream, runs Deep Learning models, detects dangerous events (falls, fainting, aggression, crowd anomalies). Outputs structured Event Triggers. |
| **Pillar 2 — Camera-Based Geo-Fencing** | Computer vision defines virtual zone boundaries inside the camera view. Tracks people as they move between zones. No GPS needed. |
| **Pillar 3 — Blockchain Identity (DONE)** | Encrypted tourist identity stored off-chain in ADM. Blockchain smart contract records permission events. ADM releases minimum identity to responders when emergency confirmed. |

### Live Demo Setup
- Phone acts as camera — streams live video over Wi-Fi to PC
- PC receives stream via IP camera URL (RTSP or HTTP MJPEG)
- AI Python process on PC ingests stream, runs detection, overlays results on screen
- Event detection → Event Trigger JSON → server → blockchain layer
- For demo: blockchain layer simulated with confirmation message on screen

---

## 2. Phone Camera → PC: Integration Pipeline

### 2.1 Approach A — IP Webcam App (Recommended for Demo)

| Step | Detail |
|------|--------|
| 1. Install App | 'IP Webcam' app (Pavel Khlebovich) on Android. Free. |
| 2. Start Server | Open app → 'Start server'. Shows IP:port (e.g., `http://192.168.1.5:8080`) |
| 3. Connect | Phone & PC on same Wi-Fi or phone hotspot |
| 4. Stream URL | `http://192.168.1.5:8080/video` (MJPEG) or `rtsp://192.168.1.5:8080/h264_ulaw.sdp` (RTSP) |
| 5. OpenCV | `cap = cv2.VideoCapture('http://192.168.1.5:8080/video')` |

### 2.2 Approach B — Custom Phone App (If Required for Capstone)

**Spec:** Android Kotlin + CameraX + NanoHTTPD. 3 screens: Home (Start/Stop + IP), Live Preview, Settings (resolution/port). MJPEG over HTTP protocol. 720p, JPEG quality 70-80%, 15-30 FPS.

### 2.3 Network Setup
- **Recommended:** Phone mobile hotspot → PC connects to it. Self-contained, works anywhere.
- **Alternative:** Same Wi-Fi router, or USB tethering (lowest latency).

---

## 3. PC AI Engine — Processing Pipeline

| Stage | What Happens |
|-------|-------------|
| 1. Frame Ingestion | OpenCV reads frame from phone stream. Target ≥15 FPS. |
| 2. Person Detection | YOLOv8 → bounding boxes for all persons. ~20–50ms on laptop GPU. |
| 3. Tracking | ByteTrack assigns stable tracking IDs across frames. |
| 4. Zone Assignment | Point-in-polygon test per tracked person → assign ZoneID. |
| 5. Feature Extraction | 30-frame sequence of pose/bbox features per person. |
| 6. Classification | LSTM/Transformer → event_type + confidence_score. High ≥0.85 → alert. Medium 0.50–0.84 → review. |
| 7. Overlay & Display | Bounding boxes, tracking IDs, zone labels, event labels on frame. |
| 8. Event Trigger | JSON Event Trigger emitted to server. |

### Events to Detect

| Event | Demo Method |
|-------|-------------|
| Fall Detection | Team member falls to floor. AI detects within 5 sec. |
| Lying Still / Immobility | Person remains on floor >10 sec. Health score escalates. |
| Aggression / Fighting | Two people simulate scuffle. AI detects rapid close-proximity motion. |
| Zone Violation | Person crosses geo-fence boundary. |
| Crowd Density (optional) | Multiple people crowd into one zone. |

### PC Screen Display
- Live camera feed with green bounding boxes + tracking IDs (T-001, T-002)
- Zone labels (ZONE-A, RESTRICTED)
- Event popups (⚠ FALL DETECTED — T-001 — ZONE-A — 97%)
- Health score and crime score bars per tracked person
- Emergency trigger: 🚨 Smart Contract Called → ADM Releasing Identity

---

## 4. Camera-Based Geo-Fencing

1. Capture reference frame from phone stream
2. Draw zone polygons via mouse-click GUI tool (save as JSON config)
3. AI loads zone polygons at startup
4. Runtime: point-in-polygon test per tracked person per frame
5. Restricted zone entry → immediate Zone_Violation event

```json
{
  "zones": [
    { "zone_id": "ZONE-A", "type": "Normal", "polygon": [[100,200],[400,200],[400,500],[100,500]] },
    { "zone_id": "ZONE-B", "type": "Restricted", "polygon": [[420,200],[700,200],[700,500],[420,500]] }
  ]
}
```

---

## 5. Event Trigger Schema

```json
{
  "event_type": "Fall | Faint | Lying_Still | Aggression | Zone_Violation | Crowd_Surge",
  "confidence_level": "High | Medium",
  "confidence_score": 0.0-1.0,
  "health_score_delta": -30,
  "crime_score_delta": 0,
  "tourist_id": "T-001",
  "zone_id": "ZONE-A",
  "camera_id": "PHONE-CAM-01",
  "timestamp": "2026-03-16T14:22:05Z",
  "clip_url": "internal://clips/clip_14220500.mp4"
}
```

**Confidence Routing:**
- High ≥ 0.85 → Direct alert → server → smart contract
- Medium 0.50–0.84 → Flagged for human review
- Low < 0.50 → Discarded, logged only

---

## 6. AI Model Specifications

### Individual Behaviour
- **Person Detection:** YOLOv8n/s (ultralytics), per frame
- **Tracking:** ByteTrack (built into ultralytics)
- **Pose Estimation (optional):** YOLOv8-pose for skeleton keypoints
- **Temporal Classifier:** LSTM 2 layers, hidden 256, 30-frame sliding window
- **Training Data:** UR Fall Detection, NTU RGB+D, UCF-Crime
- **Target:** >90% F1, Fall recall >95%

### Crowd Analysis
- **Count:** YOLOv8 person count per zone or CSRNet
- **Density:** Zone area / person count > threshold → Overcrowding
- **Optical Flow:** OpenCV Farneback for surge detection

---

## 7. Software Components to Build

| Component | Tech |
|-----------|------|
| Phone App | Kotlin + CameraX + NanoHTTPD (or IP Webcam app for demo) |
| PC AI Engine | Python: ultralytics, OpenCV, PyTorch, ByteTrack |
| AI Modules | `stream_reader.py → detector.py → tracker.py → zone_manager.py → event_trigger.py → display.py` |
| Central Server | Python Flask + Socket.IO |
| Dashboard (optional) | Flask web app on localhost with real-time scores, event log, alerts |
| Blockchain (DONE) | Solidity smart contract + ADM — already built |

---

## 8. Tech Stack

| Component | Technology |
|-----------|-----------|
| Phone App | Kotlin + CameraX + NanoHTTPD (or IP Webcam app) |
| PC Deep Learning | PyTorch (CUDA), ultralytics YOLOv8 |
| Video Ingestion | OpenCV cv2.VideoCapture |
| Tracking | ByteTrack / DeepSORT |
| Temporal Model | PyTorch LSTM/Transformer |
| Crowd Counting | YOLOv8 count or CSRNet |
| Optical Flow | OpenCV Farneback |
| Server | Python Flask + Socket.IO |
| Dashboard | Flask + HTML/CSS/JS + Socket.IO |
| Blockchain (DONE) | Solidity + ADM |

---

## 9. Implementation Roadmap

| Phase | Weeks | Key Milestone |
|-------|-------|--------------|
| Phase 1 — Setup & Phone Stream | 1–2 | Phone stream received and displayed on PC |
| Phase 2 — Detection & Tracking | 3–5 | Fall + aggression detected end-to-end with overlays |
| Phase 3 — Crowd & Vibration | 6–7 | All event types detectable |
| Phase 4 — Full Integration & Demo | 8–10 | Complete demo: phone → AI → detection → emergency simulation |

---

## 10. Minimum Hardware

| Component | Spec |
|-----------|------|
| GPU | NVIDIA CUDA (GTX 1050+). CPU-only works but slower. |
| RAM | 8 GB min, 16 GB recommended |
| Python | 3.9+ with PyTorch CUDA, OpenCV, ultralytics |
| Network | Same Wi-Fi or mobile hotspot |
