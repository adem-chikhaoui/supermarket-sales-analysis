"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel
from typing import List, Dict, Any

class AnalysisResponse(BaseModel):
    """Response model for analysis results"""
    total_revenue: float
    total_transactions: int
    average_rating: float
    sales_by_city: Dict[str, float]
    sales_by_product_line: Dict[str, float]
    payment_methods: Dict[str, int]
    dataset_preview: List[Dict[str, Any]]
    dataset_info: Dict[str, Any]

class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    details: str = None
