from typing import Dict, Any, List


class DashboardPublisher:
    def __init__(self, config: Any = None):
        self.config = config
        self.published_metrics: List[Dict[str, Any]] = []

    async def publish_metrics(self, metric_name: str, value: Any) -> None:
        self.published_metrics.append({"name": metric_name, "value": value})
