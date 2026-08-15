from robot_base.core.base_task import BaseTask


class InspectionTask(BaseTask):
    task_id: str
    task_type: str = "defect_inspection"
    zone_id: str = "zone_1"

    def is_valid(self) -> bool:
        return len(self.task_id) > 0
