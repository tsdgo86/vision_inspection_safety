from robot_base.core.base_orchestrator import BaseConfig
from robot_base.core.base_task import BaseTask


class InspectionConfig(BaseConfig):
    camera_device_id: int = 0
    confidence_threshold: float = 0.85


class InspectionTask(BaseTask):
    task_id: str
    task_type: str = "defect_inspection"
    zone_id: str = "zone_1"

    def is_valid(self) -> bool:
        return len(self.task_id) > 0
