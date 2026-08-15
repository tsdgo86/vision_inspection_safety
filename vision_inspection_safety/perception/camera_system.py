from typing import List, Dict, Any
from robot_base.perception.base_perception import BasePerception
from robot_base.core.base_state import BaseState


class CameraSystem(BasePerception):
    def __init__(self, config: Any):
        self.config = config

    async def read_sensors(self) -> BaseState:
        return BaseState(timestamp="100.0", robot_id=getattr(self.config, "robot_id", "vision_edge_01"))

    async def detect_objects(self, sensor_data: BaseState) -> List[Dict[str, Any]]:
        return [{"sample_id": "img_001", "has_defect": False, "confidence": 0.94}]

    async def validate_detection_confidence(self, detections: List[Dict[str, Any]]) -> bool:
        return len(detections) > 0 and detections[0].get("confidence", 0.0) >= 0.8
