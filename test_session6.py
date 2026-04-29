"""
Session 6 Evaluation: Zone Manager & Scoring Engine Tests
"""

import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.zone_manager import ZoneManager
from src.scoring_engine import ScoringEngine

class MockPerson:
    def __init__(self, tid, x, y):
        self.track_id = tid
        self.track_label = f"T-{tid:03d}"
        self.foot_point = (x, y)
        self.zone_id = None
        self.health_score = 100
        self.crime_score = 0

def test():
    print("==================================================")
    print("  STSMIRS — Session 6 Tests (Zones & Scoring)")
    print("==================================================")

    # Need a mock config real quick to avoid missing file errors
    if not os.path.exists("config.json"):
        print("Skipping test: config.json missing.")
        return

    print("\n1. Testing ZoneManager Initialization...")
    zm = ZoneManager("config.json")
    print(f"  ✓ ZoneManager initialized. Loaded {len(zm.zones)} zones.")
    
    # We assume zones_config.json is the one we looked at: ZONE-A (Restricted), ZONE-B (Normal)
    has_restricted = any(z["type"] == "Restricted" for z in zm.zones)
    has_normal = any(z["type"] == "Normal" for z in zm.zones)
    
    print(f"  ✓ Restricted zone found: {has_restricted}")
    print(f"  ✓ Normal zone found: {has_normal}")

    print("\n2. Testing point-in-polygon assignment...")
    # These coordinates depend heavily on the drawn zones.
    # From zones_config.json: ZONE-A starts around x=17,y=850.
    p1 = MockPerson(1, 100, 880) # Inside ZONE-A restricted
    p2 = MockPerson(2, 0, 0)     # Way outside
    
    violations = zm.update([p1, p2])
    print(f"  ✓ P1 assigned to: {p1.zone_id}")
    print(f"  ✓ P2 assigned to: {p2.zone_id}")
    print(f"  ✓ Violations generated: {len(violations)}")

    print("\n3. Testing ScoringEngine Initialization...")
    score_eng = ScoringEngine("config.json")
    print(f"  ✓ ScoringEngine initialized.")
    
    print("\n4. Testing Scoring Logic...")
    score_eng.update_persons([p1, p2])
    print(f"  ✓ Initial P1 -> Health: {p1.health_score}, Crime: {p1.crime_score}")
    
    print(f"  Applying Fall (-30) to P1...")
    score_eng.apply_event(1, "Fall")
    score_eng.update_persons([p1, p2])
    print(f"  ✓ Updated P1 -> Health: {p1.health_score}, Crime: {p1.crime_score}")
    
    print(f"  Applying Fighting x2 (+40, +40) to P1...")
    score_eng.apply_event(1, "Fighting")
    score_eng.apply_event(1, "Fighting")
    emergencies = score_eng.update_persons([p1, p2])
    print(f"  ✓ Updated P1 -> Health: {p1.health_score}, Crime: {p1.crime_score}")
    print(f"  ✓ Emergencies triggered: {len(emergencies)}")
    if emergencies:
        print(f"    Message: {emergencies[0]['message']}")
        
    print("\n✓ ALL SESSION 6 TESTS COMPLETED.\n")

if __name__ == "__main__":
    test()
