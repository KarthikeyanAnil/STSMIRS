"""Quick import + render test for Session 4 display module."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

print("Testing display.py import...")
from src.display import DisplayEngine
display = DisplayEngine("config.json")
print(f"  Window: {display.window_name}")

print("\nTesting render on blank frame (no persons)...")
blank = np.zeros((480, 640, 3), dtype=np.uint8)
output = display.render(blank, persons=[], zones=[], fps=15.2)
print(f"  Output shape: {output.shape} -> OK")

print("\nTesting render with mock person...")
from src.tracker import TrackedPerson
p = TrackedPerson(track_id=1, bbox=[100, 100, 200, 300], confidence=0.92)
p.zone_id = "ZONE-A"
p.health_score = 75
p.crime_score = 20
output = display.render(blank, persons=[p], zones=[], fps=14.0)
print(f"  Output with person: {output.shape} -> OK")

print("\nTesting alert + emergency...")
display.add_alert("FALL DETECTED - T-001 - 97%", level="danger")
display.trigger_emergency()
output = display.render(blank, persons=[p], zones=[], fps=14.0)
print(f"  Output with alerts: {output.shape} -> OK")

print("\n--- ALL SESSION 4 TESTS PASSED ---")
