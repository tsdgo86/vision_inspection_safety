from typing import Dict, Any, List


class AlertManager:
    def __init__(self, config: Any = None):
        self.config = config
        self.alerts: List[Dict[str, Any]] = []

    async def publish_alert(self, level: str, message: str, payload: Dict[str, Any] = None) -> None:
        self.alerts.append({
            "level": level,
            "message": message,
            "payload": payload or {}
        })
