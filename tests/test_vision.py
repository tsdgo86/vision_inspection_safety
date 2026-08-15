import pytest
import asyncio
from vision_inspection_safety.config import InspectionConfig
from vision_inspection_safety.tasks import InspectionTask
from vision_inspection_safety.orchestrator import VisionInspectionRobot


@pytest.mark.asyncio
async def test_vision_orchestrator():
    config = InspectionConfig(robot_id="vision_edge_01")
    app = VisionInspectionRobot(config=config)

    task = InspectionTask(task_id="insp_01", zone_id="conveyor_A")
    await app._container.task_queue().enqueue(task)
    await app.run(max_loops=1)

    events = app._container.data_engine().events
    assert len(events) == 1
    assert events[0].event_type == "inspection_complete"
