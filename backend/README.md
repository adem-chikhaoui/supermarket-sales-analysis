# Backend API Documentation

## Overview

FastAPI-based REST API for analyzing supermarket sales data.

## Installation

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Server

```bash
python run.py
```

The API will be available at: `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Endpoints

### Health Check
```
GET /health
```
Returns server health status

### Test Endpoint
```
GET /api/test
```
Test endpoint to verify API is working

### Analyze Sales Data
```
POST /api/analyze
Content-Type: multipart/form-data

Body:
  file: CSV file
```

**Response:**
```json
{
  "total_revenue": 123456.78,
  "total_transactions": 1000,
  "average_rating": 8.5,
  "sales_by_city": {...},
  "sales_by_product_line": {...},
  "payment_methods": {...},
  "dataset_preview": [...],
  "dataset_info": {...}
}
```

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py          # API endpoints
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py         # Pydantic models
│   ├── services/
│   │   ├── __init__.py
│   │   └── analyzer.py        # Business logic
│   ├── __init__.py
│   └── main.py                # FastAPI app
├── requirements.txt
├── run.py
└── .env.example
```

## Environment Variables

Create a `.env` file based on `.env.example`:

```
HOST=0.0.0.0
PORT=8000
ENVIRONMENT=development
```

## Development

### Add New Endpoint

1. Add route in `app/api/routes.py`
2. Add Pydantic model in `app/models/schemas.py` (if needed)
3. Add business logic in `app/services/` (if needed)

### Testing

```bash
# Using curl
curl http://localhost:8000/health

# Upload test file
curl -X POST http://localhost:8000/api/analyze \
  -F "file=@../data/supermarket_sales.csv"
```

## Dependencies

- **fastapi**: Modern web framework
- **uvicorn**: ASGI server
- **pandas**: Data analysis
- **python-multipart**: File upload support
- **python-dotenv**: Environment variables

## CORS Configuration

Configured for development with these allowed origins:
- http://localhost:5173 (Vite)
- http://localhost:8080 (Vue CLI)
- http://localhost:3000 (Alternative)

Update `app/main.py` for production.
