import pytest
from vision_inspection_safety.config import InspectionConfig
from vision_inspection_safety.tasks import InspectionTask
from vision_inspection_safety.orchestrator import VisionInspectionRobot


@pytest.mark.asyncio
async def test_vision_inspection_e2e_pipeline():
    config = InspectionConfig(robot_id="vision_e2e_01")
    app = VisionInspectionRobot(config=config)

    task = InspectionTask(task_id="inspection_e2e_88", zone_id="quality_line_3")
    await app._container.task_queue().enqueue(task)
    await app.run(max_loops=1)

    events = app._data_engine.events
    assert len(events) == 1
    assert events[0].event_type == "inspection_complete"
    assert events[0].payload["zone_id"] == "quality_line_3"

    dashboard_metrics = app._container.dashboard().published_metrics
    assert len(dashboard_metrics) == 2
    assert dashboard_metrics[0]["name"] == "confidence"
