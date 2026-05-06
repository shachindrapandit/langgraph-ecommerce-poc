from pydantic import BaseModel
from typing import List, Optional

class ProductSchema(BaseModel):
    color: Optional[str]
    size: Optional[str]
    attributes: Optional[List[str]]
    gst: Optional[float]
    confidence_score: float
    missing_fields: List[str]