# STSMIRS — AI Context Profile
> Paste this entire text at the start of any new AI conversation to get it up to speed instantly.

---

## Project Identity
- **Name:** STSMIRS — Smart Tourist Safety Monitoring & Incident Response System
- **University:** Lovely Professional University | Capstone Project-1
- **Team:** 4 members
- **Project Directory:** `C:\Users\B.V.Preetham reddy\.gemini\antigravity\scratch\fight-detection-ai\`

## What STSMIRS Is
A real-time AI tourist safety system with 3 pillars:
1. **AI Detection** — Python on PC ingests live phone camera stream, runs YOLOv8 + ByteTrack + LSTM to detect: Falls, Fainting, Lying Still, Aggression/Fighting, Zone Violations, Crowd Surges
2. **Camera Geo-Fencing** — Virtual zone polygons drawn on camera view (no GPS). Tracks people across zones. Restricted zone entry = alert.
3. **Blockchain Identity (ALREADY BUILT)** — Encrypted tourist data in ADM (off-chain). Smart contract on-chain records permission events. ADM releases minimum identity to responders on confirmed emergency. Time-bound key deletion after visit+48h.

## Architecture
```
Phone Camera (IP Webcam app or custom Android app)
     ↓ Wi-Fi (MJPEG/RTSP)
PC — OpenCV VideoCapture
     ↓
YOLOv8 Person Detection → ByteTrack Tracking → Zone Assignment
     ↓
LSTM Temporal Classifier (30-frame sliding window)
     ↓
Event Trigger JSON (event_type, confidence, health/crime score delta)
     ↓
Flask Server → Score Update → Threshold Check
     ↓
Blockchain Smart Contract (simulated in demo) → ADM Identity Release
     ↓
PC Display: Live feed + bounding boxes + IDs + zone labels + scores + alerts
```

## Event Trigger Schema
```json
{
  "event_type": "Fall|Faint|Lying_Still|Aggression|Zone_Violation|Crowd_Surge",
  "confidence_level": "High|Medium",
  "confidence_score": 0.0-1.0,
  "health_score_delta": -30,
  "crime_score_delta": 0,
  "tourist_id": "T-001",
  "zone_id": "ZONE-A",
  "camera_id": "PHONE-CAM-01",
  "timestamp": "ISO-8601"
}
```
Confidence routing: High ≥0.85 → direct alert. Medium 0.50–0.84 → human review. Low <0.50 → discard.

## Tech Stack
- **Phone:** IP Webcam app (demo) or Kotlin + CameraX + NanoHTTPD (custom app)
- **PC AI:** Python 3.9+, PyTorch (CUDA), ultralytics YOLOv8, OpenCV, ByteTrack
- **Temporal Model:** LSTM 2-layer hidden-256, 30-frame window
- **Training Data:** UR Fall Detection, NTU RGB+D, UCF-Crime + team's own recorded data
- **Crowd:** YOLOv8 count per zone + OpenCV Farneback optical flow
- **Server:** Flask + Socket.IO
- **Dashboard:** Flask web UI on localhost (optional but impressive for demo)
- **Blockchain:** Solidity + ADM (DONE — do not re-implement)

## AI Modules (PC)
`stream_reader.py → detector.py → tracker.py → zone_manager.py → event_trigger.py → display.py`
Config: `config.json` with phone stream URL, zone polygons, confidence thresholds, score thresholds.

## Geo-Fencing
- Polygon zones drawn on reference frame via mouse-click GUI tool
- Saved as `zones_config.json`
- Runtime: point-in-polygon test per tracked person per frame
- Zone types: Normal, Restricted

## Data Collection (Team of 4)
- **Face enrollment:** 2 videos per person (indoor + outdoor), 30s each, slow head rotation
- **Activity videos:** 1 video per person per activity (walking 30s, running 15s, loitering 30s, fighting 30s in pairs)
- **Geofencing:** No pre-recorded data needed — zones drawn live on camera feed
- Script extracts ~200-500 frames per video automatically
- Folder structure: `project_videos/faces/`, `project_videos/activities/`, `project_videos/fighting/`

## What's Already Done
- [x] Blockchain & ADM layer (built by teammate)
- [x] Data Collection Guide created (`DATA_COLLECTION_GUIDE.md`)
- [x] Full project brief saved (`STSMIRS_FULL_BRIEF.md`)
- [ ] Phone → PC stream setup
- [ ] AI detection pipeline (YOLOv8 + ByteTrack + LSTM)
- [ ] Geo-fencing module
- [ ] Face recognition & identity overlay
- [ ] Flask server + dashboard
- [ ] Dataset processing scripts
- [ ] Full integration & demo rehearsal

## Key Design Decisions
- Phone camera streams via IP Webcam app for simplicity (custom app optional)
- Mobile hotspot recommended for demo (venue-independent)
- Face recognition for team identification (name + unique ID overlay)
- Health score + crime score per tracked person (updating in real-time)
- Emergency simulation: score drops below threshold → display fake smart contract trigger + ADM identity release on screen
- Minimum hardware: NVIDIA GPU (GTX 1050+), 8GB RAM, Python 3.9+

## Important Notes
- The blockchain section is DONE. Do NOT re-implement it. Simulate it in demo with screen messages.
- For demo, OpenCV window with overlays is sufficient. Flask dashboard is a bonus.
- All AI runs on PC. Phone is just a camera — no AI on phone.
- Target: ≥15 FPS processing, Fall recall >95%, overall F1 >90%
