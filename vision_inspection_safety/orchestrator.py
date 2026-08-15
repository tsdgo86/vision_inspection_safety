from typing import Dict, Any
from dependency_injector import containers, providers
import time

from robot_base.core.base_orchestrator import BaseRobotApplication, BaseTask, BaseEvent
from robot_base.core.container import TaskQueue, EventBus

from vision_inspection_safety.config import InspectionConfig
from vision_inspection_safety.tasks import InspectionTask
from vision_inspection_safety.perception.camera_system import CameraSystem
from vision_inspection_safety.perception.image_preprocessor import ImagePreprocessor
from vision_inspection_safety.perception.edge_inference import EdgeInferenceEngine
from vision_inspection_safety.safety.rule_engine import SafetyRuleEngine
from vision_inspection_safety.safety.alert_manager import AlertManager
from vision_inspection_safety.ml.vision_trainer import VisionModelTrainer
from vision_inspection_safety.ml.drift_monitor import DriftMonitor
from vision_inspection_safety.data.dataset_manager import DatasetManager
from vision_inspection_safety.data.data_engine import DataEngine
from vision_inspection_safety.dashboard.publisher import DashboardPublisher


class VisionContainer(containers.Container):
    config = providers.Configuration()

    perception = providers.Singleton(CameraSystem, config=config)
    image_preprocessor = providers.Singleton(ImagePreprocessor, config=config)
    edge_inference = providers.Singleton(EdgeInferenceEngine, config=config)
    safety_runtime = providers.Singleton(SafetyRuleEngine, config=config)
    alert_manager = providers.Singleton(AlertManager, config=config)
    vision_trainer = providers.Singleton(VisionModelTrainer, config=config)
    drift_monitor = providers.Singleton(DriftMonitor, config=config)
    dataset_manager = providers.Singleton(DatasetManager)
    data_engine = providers.Singleton(DataEngine, config=config)
    dashboard = providers.Singleton(DashboardPublisher, config=config)
    task_queue = providers.Singleton(TaskQueue)
    event_bus = providers.Singleton(EventBus)


class VisionInspectionRobot(BaseRobotApplication):
    """Concrete Orchestrator for Vision Inspection Robot."""

    def __init__(self, config: InspectionConfig):
        self.inspection_config = config
        super().__init__(config)

    def _build_container(self) -> containers.Container:
        container = VisionContainer()
        container.data_engine.reset()
        container.task_queue.reset()
        container.event_bus.reset()
        container.alert_manager.reset()
        container.dashboard.reset()
        container.config.from_dict(self.inspection_config.model_dump())
        return container

    async def initialize_modules(self) -> None:
        pass

    async def execute_task(self, task: InspectionTask) -> BaseEvent:
        robot_id = self.config.robot_id

        # Step 1: Camera capture & preprocessing
        sensor_data = await self._container.perception().read_sensors()
        processed_img = await self._container.image_preprocessor().preprocess(sensor_data)
        detections = await self._container.perception().detect_objects(sensor_data)

        # Step 2: Edge AI Inference
        inference_result = await self._container.edge_inference().estimate_object_pose(detections[0])

        # Step 3: Safety Rule Engine & Alert Manager
        is_safe = await self._container.safety_runtime().approve_action(inference_result)
        if inference_result.get("defect_type") != "none":
            await self._container.alert_manager().publish_alert(
                level="WARNING",
                message=f"Defect detected in zone {task.zone_id}",
                payload=inference_result
            )

        # Step 4: Model Drift Monitoring
        recent_events = self._container.data_engine().events
        drift_metrics = await self._container.drift_monitor().calculate_current_metrics(recent_events)
        retrain_recommendation = await self._container.drift_monitor().recommend_retraining()

        # Step 5: Dashboard Metric Publishing
        await self._container.dashboard().publish_metrics("confidence", detections[0].get("confidence"))
        await self._container.dashboard().publish_metrics("accuracy", drift_metrics.get("current_accuracy"))

        # Step 6: Log Event & Return
        return BaseEvent(
            event_id=f"evt_{task.task_id}",
            event_type="inspection_complete",
            timestamp=str(time.time()),
            robot_id=robot_id,
            payload={
                "zone_id": task.zone_id,
                "inference": inference_result,
                "retrain_recommended": retrain_recommendation
            }
        )

    async def shutdown(self) -> None:
        pass
