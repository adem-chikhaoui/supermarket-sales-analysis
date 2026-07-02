"""
API routes for sales analysis
"""
import pandas as pd
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from app.services.analyzer import SalesAnalyzer
from app.models.schemas import AnalysisResponse, ErrorResponse

router = APIRouter(prefix="/api", tags=["analysis"])

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_sales(file: UploadFile = File(...)):
    """
    Upload CSV file and get analysis results
    
    - **file**: CSV file containing sales data
    
    Returns comprehensive analysis including:
    - Total revenue
    - Total transactions
    - Average rating
    - Sales by city
    - Sales by product line
    - Payment methods distribution
    - Dataset preview
    """
    # Validate file type
    if not file.filename.endswith('.csv'):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload a CSV file."
        )
    
    try:
        # Read file content
        content = await file.read()
        
        # Validate file is not empty
        if len(content) == 0:
            raise HTTPException(
                status_code=400,
                detail="Empty file. Please upload a valid CSV file."
            )
        
        # Create analyzer and run analysis
        analyzer = SalesAnalyzer(content)
        results = analyzer.analyze_all()
        
        return JSONResponse(content=results)
    
    except pd.errors.EmptyDataError:
        raise HTTPException(
            status_code=400,
            detail="Empty or invalid CSV file."
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing file: {str(e)}"
        )

@router.get("/test")
async def test_endpoint():
    """Test endpoint to verify API is working"""
    return {
        "status": "ok",
        "message": "API is working correctly"
    }
