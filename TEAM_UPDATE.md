# STSMIRS Project Update (Sessions 1-5 Complete) 🚀

Hey team! We’ve successfully built the first half of the **STSMIRS (Smart Tourist Safety Monitoring & Incident Response System)** AI pipeline. 

The AI is now capable of connecting to a phone's live video stream, detecting people, tracking their movements assigning them unique IDs, rendering professional visual overlays, and we have a working tool to draw virtual security zones (geo-fences).

## 📊 What's Built So Far

| Module | Status | What it does |
|--------|--------|--------------|
| **1. Skeleton & Config** | ✅ DONE | Project folder structure and `config.json` setup. |
| **2. Stream Reader** | ✅ DONE | Connects to the IP Webcam app on the phone via Wi-Fi and pulls video frames into the laptop. |
| **3. AI Detector & Tracker** | ✅ DONE | Uses **YOLOv8** to detect people and **ByteTrack** to track them across frames (assigning IDs like "T-001"). |
| **4. Display Engine** | ✅ DONE | Renders the "Hacker HUD" — tracking boxes, trajectory trails, score bars, alert popups, and the blockchain emergency banner. |
| **5. Zone Drawer Tool** | ✅ DONE | An interactive GUI that lets us click on the camera feed to draw virtual polygons on the floor (Normal vs. Restricted zones). |

---

## 💻 How to Run and Test the System

To see what we've built, follow these steps on the laptop where the code is installed:

### Step 1: Start the Phone Camera
1. Connect the phone and laptop to the **same Wi-Fi** (or use a mobile hotspot).
2. Open the **IP Webcam** app on the phone.
3. Tap **"Start server"** at the bottom.
4. Note the URL shown on screen (e.g., `http://192.168.137.37:8080`). Ensure this URL is correctly updated in the `d:\fight-detection-ai\config.json` file under `stream > url`.

### Step 2: Activate the Virtual Environment
Open a terminal in VS Code (or PowerShell) and run:
```powershell
cd d:\fight-detection-ai
.\venv\Scripts\Activate.ps1
```
*(You should see `(venv)` appear at the start of your prompt).*

### Step 3: Draw Your Geofence Zones
Run the Zone Drawer tool to define the areas we want to monitor:
```powershell
python tools/zone_drawer.py
```
- A window will pop up showing the camera view.
- Press **`c`** to clear the default placeholder zones.
- **Click anywhere** to draw a custom polygon on the floor. Hit **ENTER** to finish the shape.
- Press **`n`** for a Normal (Green) zone or **`r`** for a Restricted (Red) zone.
- Press **`s`** to **SAVE** the zones to the configuration file, then press **`q`** to quit.

### Step 4: Run the Live AI Tracker & Display!
Let's bring it all together. Run the display engine test:
```powershell
python src/display.py
```
- A new window will open streaming live from the phone.
- Walk in front of the camera! You will see a bounding box tracking you, your ID, your footprint marked in red, and your trajectory trail.
- The zones you drew in Step 3 will be overlaid on the floor.
- **Test the Popups:** While the feed is running, click on the video window to make sure it's active, then press **`a`** on your keyboard to trigger a test "Fall Alert", or press **`e`** to trigger the massive red "Blockchain Emergency" simulation banner!

---

## ⏭️ Next Up (Session 6 & Beyond)
Tomorrow, we will be tackling **Session 6: The Zone Manager**. 
This will take the geo-fences we drew in Step 3 and program the AI to automatically detect when a tracked person physically steps inside a "Restricted" zone to trigger a real alert!

*(Don't forget — we still need to record the team videos for the LSTM activity training later! Check `DATA_COLLECTION_GUIDE.md`)*
