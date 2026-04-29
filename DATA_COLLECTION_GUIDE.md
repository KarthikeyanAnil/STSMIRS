# 🎥 STSMIRS — Data Collection Guide
## Smart Tourist Safety Monitoring & Incident Response System

> **Team:** 4 members | **Time needed:** ~30–40 minutes total
> **Project:** STSMIRS — Real-time AI tourist safety system
> **What we're recording:** Training data for the AI to recognize our faces, detect dangerous events (falls, fainting, aggression, zone violations), and monitor zones.

---

## What We Need to Record

We need **3 types of videos** from each team member. All videos are shot on a phone camera. One person records while the other acts. **Keep the phone STILL on a table/tripod (like a CCTV) for activity videos.**

---

## 1️⃣ Face Enrollment Videos

**Purpose:** Teach the AI to recognize each of us and show our name + ID on screen.

**What to do:**
- Stand in front of the camera (~1–2 meters away)
- Look **straight** at the camera for 5 seconds
- Slowly turn head to the **left** — hold 3 sec
- Slowly turn head to the **right** — hold 3 sec
- Tilt head **slightly up**, then **slightly down**
- Look straight again

**Record 2 videos per person:**

| Setting | Duration |
|---------|----------|
| Indoors (classroom / lab) | 30 seconds |
| Outdoors (corridor / courtyard) | 30 seconds |

> **Total: 8 face videos (2 per person)**

---

## 2️⃣ Activity / Event Videos

**Purpose:** Teach the AI to detect dangerous events in real-time.

Each person records **one video per activity** from a **fixed camera angle** (phone on table/tripod like a CCTV).

| Activity | What to Do | Duration | Who |
|----------|-----------|----------|-----|
| **Normal Walking** | Walk naturally across the camera view | 30 sec | Each person (×4) |
| **Running** | Run across the camera view | 15 sec | Each person (×4) |
| **Loitering** | Stand still in one spot, look around | 30 sec | Each person (×4) |
| **Fall** | Walk normally → suddenly fall to the ground | 30 sec | Each person (×4) |
| **Lying Still (Faint)** | Fall down and stay completely still on the floor for 15+ sec | 30 sec | Each person (×4) |
| **Aggression / Fighting** | Two people act out safe pushing/shoving | 30 sec | In pairs (×2) |
| **Zone Violation** | Walk and step across a taped line on the floor | 15 sec | Each person (×4) |

> **Total: ~26 activity videos**
>
> The AI script will automatically extract 200–500 image frames from each video. You do NOT need to take screenshots or photos manually.

### ⚠️ Safety First
- For **fall videos**: fall onto a soft surface (grass, mat, cushion). Do it gently — this is acting, not real falling!
- For **fighting videos**: NO actual contact. Simulate aggressive gestures from a safe distance.

---

## 3️⃣ Geofencing (Zone Setup)

**Purpose:** Define "Normal" and "Restricted" zones that trigger alerts when someone enters.

**You don't need to record anything for this!**

During the live demo:
1. Point the camera at the demo area (hallway, lab entrance, etc.)
2. The program shows a frame on screen
3. You click with your mouse to draw polygon(s) around the zones
4. Label each zone as "Normal" or "Restricted"
5. Done — the AI monitors zone entry/exit in real-time

> **Just decide in advance which area/hallway we'll use for the demo.**
> **Optional:** Stick tape on the floor to mark zone boundaries visually — makes the demo look professional!

---

## 📋 Recording Checklist

Print this or screenshot it. Check off as you go.

### Face Videos
- [ ] Person 1 — Indoor face video (30s)
- [ ] Person 1 — Outdoor face video (30s)
- [ ] Person 2 — Indoor face video (30s)
- [ ] Person 2 — Outdoor face video (30s)
- [ ] Person 3 — Indoor face video (30s)
- [ ] Person 3 — Outdoor face video (30s)
- [ ] Person 4 — Indoor face video (30s)
- [ ] Person 4 — Outdoor face video (30s)

### Activity Videos (FIXED camera angle — phone on table/tripod)
- [ ] Person 1 — Normal Walking (30s)
- [ ] Person 2 — Normal Walking (30s)
- [ ] Person 3 — Normal Walking (30s)
- [ ] Person 4 — Normal Walking (30s)
- [ ] Person 1 — Running (15s)
- [ ] Person 2 — Running (15s)
- [ ] Person 3 — Running (15s)
- [ ] Person 4 — Running (15s)
- [ ] Person 1 — Loitering (30s)
- [ ] Person 2 — Loitering (30s)
- [ ] Person 3 — Loitering (30s)
- [ ] Person 4 — Loitering (30s)
- [ ] Person 1 — Fall (30s) ⚠ use soft surface
- [ ] Person 2 — Fall (30s) ⚠ use soft surface
- [ ] Person 3 — Fall (30s) ⚠ use soft surface
- [ ] Person 4 — Fall (30s) ⚠ use soft surface
- [ ] Person 1 — Lying Still / Faint (30s)
- [ ] Person 2 — Lying Still / Faint (30s)
- [ ] Person 3 — Lying Still / Faint (30s)
- [ ] Person 4 — Lying Still / Faint (30s)
- [ ] Pair 1 (Person 1 + 2) — Aggression/Fighting (30s)
- [ ] Pair 2 (Person 3 + 4) — Aggression/Fighting (30s)
- [ ] Person 1 — Zone Violation (walk across taped line, 15s)
- [ ] Person 2 — Zone Violation (walk across taped line, 15s)
- [ ] Person 3 — Zone Violation (walk across taped line, 15s)
- [ ] Person 4 — Zone Violation (walk across taped line, 15s)

### Area / Geofencing
- [ ] Decide which hallway / area to use for the demo
- [ ] Optional: Stick tape on floor to mark zone boundaries

---

## 📁 How to Organize the Files

Create this folder structure and drop videos in:

```
project_videos/
├── faces/
│   ├── person1_indoor.mp4
│   ├── person1_outdoor.mp4
│   ├── person2_indoor.mp4
│   ├── person2_outdoor.mp4
│   ├── person3_indoor.mp4
│   ├── person3_outdoor.mp4
│   ├── person4_indoor.mp4
│   └── person4_outdoor.mp4
├── walking/
│   ├── person1_walking.mp4
│   ├── person2_walking.mp4
│   ├── person3_walking.mp4
│   └── person4_walking.mp4
├── running/
│   ├── person1_running.mp4
│   ├── person2_running.mp4
│   ├── person3_running.mp4
│   └── person4_running.mp4
├── loitering/
│   ├── person1_loitering.mp4
│   └── ...
├── fall/
│   ├── person1_fall.mp4
│   └── ...
├── lying_still/
│   ├── person1_faint.mp4
│   └── ...
├── fighting/
│   ├── pair1_fighting.mp4
│   └── pair2_fighting.mp4
├── zone_violation/
│   ├── person1_zone_violation.mp4
│   └── ...
```

> Replace "person1" with actual names (e.g., `preetham_indoor.mp4`).

---

## ⚡ Important Tips

1. **Same Wi-Fi** — Phone and laptop must be on the same Wi-Fi network (or use mobile hotspot)
2. **Good lighting** — Record in well-lit areas, avoid harsh shadows on face
3. **Steady camera** — For activity videos, keep the phone STILL (prop it up like a CCTV)
4. **Normal clothes** — Wear what you'd normally wear to university
5. **No filters** — Record in normal phone camera mode, no beauty filters or effects
6. **Same location** — Try to record all activity videos in the SAME area you plan to demo in
7. **720p is fine** — No need for 4K. 720p or 1080p is perfect.

---

## 🏗️ What Happens After Recording

1. ✅ You record and organize all videos (~30–40 min)
2. ✅ Drop them in the folder structure above
3. ✅ The AI pipeline will:
   - Extract face data → train face recognition model
   - Extract activity frames → train event classifier (Fall / Faint / Aggression / Normal)
   - Set up real-time detection from phone camera stream
   - Display live feed on laptop with: bounding boxes, names, IDs, zone labels, health/crime scores, event alerts
4. ✅ During demo: draw geo-fence zones live on the camera feed

---

## 🎯 What the Final Demo Looks Like

```
Phone Camera (IP Webcam) → Wi-Fi → Laptop Screen showing:

┌──────────────────────────────────────────────────┐
│  STSMIRS Live Feed                        [REC●] │
│                                                  │
│  ┌──────────┐ ZONE-A (Normal)                    │
│  │ Person 1 │ Name: Preetham | ID: T-001        │
│  │  [GREEN]  │ Health: ████████ 92%              │
│  └──────────┘                                    │
│                                                  │
│  ┌──────────┐ ZONE-B (Restricted)                │
│  │ Person 2 │ ⚠ ZONE VIOLATION!                 │
│  │  [RED]    │ Name: Vinay | ID: T-002           │
│  └──────────┘                                    │
│                                                  │
│  ⚠ FALL DETECTED — T-001 — ZONE-A — Conf: 97%  │
│  🚨 EMERGENCY → Smart Contract → ADM Release     │
└──────────────────────────────────────────────────┘
```

---

**Questions? Ask in the group. Let's get this done! 🚀**

**Project:** STSMIRS — Lovely Professional University — Capstone Project-1
