from robot_base.data.base_dataset_manager import BaseDatasetManager


class DatasetManager(BaseDatasetManager):
    async def get_dataset_uri(self, dataset_id: str) -> str:
        return f"s3://inspection-datasets/{dataset_id}.tar.gz"
