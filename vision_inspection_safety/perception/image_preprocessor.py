from typing import Dict, Any


class ImagePreprocessor:
    def __init__(self, config: Any = None):
        self.config = config

    async def preprocess(self, raw_data: Any) -> Dict[str, Any]:
        return {"processed": True, "data": raw_data}
