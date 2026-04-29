"""
Session ML Evaluation: Action Detection & Event Triggers
"""

import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.action_detector import ActionDetector, TORCH_AVAILABLE
from src.event_trigger import EventTriggerEngine
from src.scoring_engine import ScoringEngine

class MockPerson:
    def __init__(self, tid):
        self.track_id = tid
        self.track_label = f"T-{tid:03d}"
        self.bbox = [100, 100, 200, 300]
        self.width = 100
        self.height = 200
        self.event_type = None
        self.zone_id = "ZONE-B"
        self.is_alert = False

class MockTracker:
    def get_velocity(self, tid):
        return (5.0, -2.0)

def test():
    print("==================================================")
    print("  STSMIRS — Session ML Tests (LSTM & Triggers)")
    print("==================================================")

    print(f"PyTorch Available: {TORCH_AVAILABLE}")

    if not os.path.exists("config.json"):
        print("Skipping test: config.json missing.")
        return

    print("\n1. Testing ActionDetector Initialization...")
    action_detector = ActionDetector("config.json")
    print(f"  ✓ Initialized. Sequence length: {action_detector.seq_len}")

    print("\n2. Testing Feature Extraction & Inference Buffer...")
    tracker = MockTracker()
    p1 = MockPerson(1)
    frame_shape = (480, 640, 3)
    
    # Run 29 frames: buffer should not trigger inference yet
    for _ in range(29):
        dets = action_detector.update([p1], tracker, frame_shape)
    
    print(f"  ✓ Sent 29 frames. Detections: {len(dets)} (expected 0)")
    
    # Run frame 30: should trigger inference
    dets = action_detector.update([p1], tracker, frame_shape)
    print(f"  ✓ Sent frame 30. Detections returned: {len(dets)} (expected 1 for fallback walking/trained model)")
    if dets:
        print(f"    Predicted action: {dets[0]['event_type']} (Conf: {dets[0]['confidence']:.2f})")
        
    print("\n3. Testing EventTriggerEngine Format Generation...")
    trigger_engine = EventTriggerEngine("config.json")
    scoring = ScoringEngine("config.json")
    
    # Manually inject a confident fighting event
    mock_action = [{"person": p1, "event_type": "Fighting", "confidence": 0.88}]
    
    events = trigger_engine.process_events(mock_action, [], scoring)
    print(f"  ✓ Events generated: {len(events)}")
    
    if events:
        ev = events[0]
        print("\n  --- EVENT PAYLOAD ---")
        for k, v in ev.items():
            print(f"  {k}: {v}")
        print("  ---------------------\n")
        
        # Verify schema core components
        assert "event_type" in ev
        assert "confidence_score" in ev
        assert "health_score_delta" in ev
        assert "timestamp" in ev
        print("  ✓ Schema verification passed.")

    print("\n✓ ALL SESSION ML TESTS COMPLETED.\n")


if __name__ == "__main__":
    test()
