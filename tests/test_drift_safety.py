import pytest
from vision_inspection_safety.config import InspectionConfig
from vision_inspection_safety.ml.drift_monitor import DriftMonitor
from vision_inspection_safety.safety.alert_manager import AlertManager
from robot_base.core.base_event import BaseEvent


@pytest.mark.asyncio
async def test_drift_monitor_and_alert_manager():
    config = InspectionConfig(robot_id="vision_01")
    drift = DriftMonitor(config=config)
    alert_mgr = AlertManager(config=config)

    # 1. Alert Manager Test
    await alert_mgr.publish_alert("WARNING", "Defect found", {"zone": "A1"})
    assert len(alert_mgr.alerts) == 1
    assert alert_mgr.alerts[0]["level"] == "WARNING"

    # 2. Drift Monitor Test with low confidence events
    events = [
        BaseEvent(event_id="e1", event_type="test", timestamp="0", robot_id="v1", payload={"confidence": 0.5}),
        BaseEvent(event_id="e2", event_type="test", timestamp="0", robot_id="v1", payload={"confidence": 0.4})
    ]
    metrics = await drift.calculate_current_metrics(events)
    assert metrics["current_accuracy"] == 0.0
    recommendation = await drift.recommend_retraining()
    assert recommendation == "RECOMMEND_RETRAIN_DATASET_V2"
