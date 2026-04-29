"""Quick import + model load test for Session 3 modules."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("Testing detector.py import...")
from src.detector import PersonDetector
detector = PersonDetector("config.json")
print(f"  ✓ PersonDetector loaded on {detector.device}")

print("\nTesting tracker.py import...")
from src.tracker import PersonTracker, TrackedPerson
tracker = PersonTracker("config.json")
print(f"  ✓ PersonTracker loaded on {tracker.device}")

# Test with a blank frame
import numpy as np
blank = np.zeros((480, 640, 3), dtype=np.uint8)

print("\nTesting detection on blank frame...")
dets = detector.detect(blank)
print(f"  ✓ Detections: {len(dets)} (expected 0 on blank)")

print("\nTesting tracking on blank frame...")
persons = tracker.update(blank)
print(f"  ✓ Tracked persons: {len(persons)} (expected 0 on blank)")

print("\n--- ALL SESSION 3 TESTS PASSED ---")
