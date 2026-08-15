from typing import Dict, Any, List, Optional
from robot_base.data.base_drift_monitor import BaseDriftMonitor
from robot_base.core.base_event import BaseEvent


class DriftMonitor(BaseDriftMonitor):
    def __init__(self, config: Any = None):
        self.config = config
        self.last_accuracy = 0.95
        self.drift_threshold = 0.85

    async def calculate_current_metrics(self, recent_events: List[BaseEvent]) -> Dict[str, Any]:
        if not recent_events:
            return {"current_accuracy": self.last_accuracy}
        low_confidence_count = sum(1 for e in recent_events if e.payload.get("confidence", 1.0) < 0.8)
        current_acc = 1.0 - (low_confidence_count / len(recent_events))
        self.last_accuracy = current_acc
        return {"current_accuracy": current_acc}

    async def detect_model_drift(self) -> bool:
        return self.last_accuracy < self.drift_threshold

    async def recommend_retraining(self) -> Optional[str]:
        if await self.detect_model_drift():
            return "RECOMMEND_RETRAIN_DATASET_V2"
        return None
