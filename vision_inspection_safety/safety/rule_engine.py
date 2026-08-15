from typing import Any
from robot_base.safety.base_safety_runtime import BaseSafetyRuntime


class SafetyRuleEngine(BaseSafetyRuntime):
    def __init__(self, config: Any = None):
        self.config = config

    async def check_emergency_stop(self) -> bool:
        return False

    async def check_collision_risk(self, world_state: Any) -> bool:
        return False

    async def check_force_limits(self, sensor_data: Any) -> bool:
        return True

    async def approve_action(self, task_or_command: Any) -> bool:
        return True

    async def trigger_safe_stop(self, reason: str) -> None:
        pass
