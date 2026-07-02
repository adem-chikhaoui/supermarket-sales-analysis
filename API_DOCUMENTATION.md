# 📡 API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Currently no authentication is required (MVP version).

---

## Endpoints

### 1. Root Endpoint

**GET /**

Returns basic API information.

**Response:**
```json
{
  "message": "Welcome to Sales Analyzer SaaS API",
  "version": "1.0.0",
  "docs": "/docs"
}
```

---

### 2. Health Check

**GET /health**

Check if the API is running.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 3. Test Endpoint

**GET /api/test**

Test endpoint to verify API connectivity.

**Response:**
```json
{
  "status": "ok",
  "message": "API is working correctly"
}
```

---

### 4. Analyze Sales Data

**POST /api/analyze**

Upload a CSV file and receive comprehensive sales analysis.

**Request:**
- **Method:** POST
- **Content-Type:** multipart/form-data
- **Body:**
  - `file` (required): CSV file containing sales data

**Example using curl:**
```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: multipart/form-data" \
  -F "file=@supermarket_sales.csv"
```

**Example using JavaScript:**
```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);

const response = await fetch('http://localhost:8000/api/analyze', {
  method: 'POST',
  body: formData
});

const data = await response.json();
```

**Success Response (200 OK):**
```json
{
  "total_revenue": 123456.78,
  "total_transactions": 1000,
  "average_rating": 8.5,
  "sales_by_city": {
    "Yangon": 45000.50,
    "Naypyitaw": 40000.30,
    "Mandalay": 38456.78
  },
  "sales_by_product_line": {
    "Health and beauty": 25000.00,
    "Electronic accessories": 30000.50,
    "Home and lifestyle": 22000.25,
    "Sports and travel": 18000.75,
    "Food and beverages": 15000.28,
    "Fashion accessories": 13456.00
  },
  "payment_methods": {
    "Cash": 350,
    "Credit card": 330,
    "Ewallet": 320
  },
  "dataset_preview": [
    {
      "Invoice ID": "750-67-8428",
      "Branch": "Alex",
      "City": "Yangon",
      "Customer type": "Member",
      "Gender": "Female",
      "Product line": "Health and beauty",
      "Unit price": 74.69,
      "Quantity": 7,
      "Sales": 548.97,
      "Date": "2019-01-05",
      "Payment": "Ewallet",
      "Rating": 9.1
    }
    // ... more rows
  ],
  "dataset_info": {
    "total_rows": 1000,
    "total_columns": 17,
    "columns": [
      "Invoice ID",
      "Branch",
      "City",
      "Customer type",
      "Gender",
      "Product line",
      "Unit price",
      "Quantity",
      "Tax 5%",
      "Sales",
      "Date",
      "Time",
      "Payment",
      "cogs",
      "gross margin percentage",
      "gross income",
      "Rating"
    ],
    "missing_values": {
      "Invoice ID": 0,
      "Branch": 0,
      // ... other columns
    }
  }
}
```

**Error Response (400 Bad Request):**
```json
{
  "detail": "Invalid file type. Please upload a CSV file."
}
```

**Error Response (400 Bad Request):**
```json
{
  "detail": "Empty file. Please upload a valid CSV file."
}
```

**Error Response (500 Internal Server Error):**
```json
{
  "detail": "Error processing file: <error message>"
}
```

---

## Response Fields

### Analysis Response

| Field | Type | Description |
|-------|------|-------------|
| `total_revenue` | float | Sum of all sales |
| `total_transactions` | int | Total number of transactions |
| `average_rating` | float | Average customer rating |
| `sales_by_city` | object | Sales amount grouped by city |
| `sales_by_product_line` | object | Sales amount grouped by product line |
| `payment_methods` | object | Count of each payment method |
| `dataset_preview` | array | First 10 rows of the dataset |
| `dataset_info` | object | Metadata about the dataset |

### Dataset Info

| Field | Type | Description |
|-------|------|-------------|
| `total_rows` | int | Number of rows in dataset |
| `total_columns` | int | Number of columns in dataset |
| `columns` | array | List of column names |
| `missing_values` | object | Count of missing values per column |

---

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request (invalid file, wrong format, etc.) |
| 500 | Internal Server Error |

---

## Required CSV Format

Your CSV file should contain these columns (minimum):
- **Sales** (numeric): Sales amount
- **City** (string): City name
- **Product line** (string): Product category
- **Payment** (string): Payment method
- **Rating** (numeric): Customer rating

### Example CSV Structure:
```csv
Invoice ID,Branch,City,Customer type,Gender,Product line,Unit price,Quantity,Sales,Date,Payment,Rating
750-67-8428,Alex,Yangon,Member,Female,Health and beauty,74.69,7,548.97,1/5/2019,Ewallet,9.1
```

---

## Rate Limiting

Currently no rate limiting (MVP version).

For production, consider:
- 100 requests per minute per IP
- 10 file uploads per hour per IP

---

## CORS Policy

Currently configured for development with these allowed origins:
- http://localhost:5173
- http://localhost:8080
- http://localhost:3000

For production, update CORS settings in `backend/app/main.py`.

---

## Interactive Documentation

Visit these URLs when the server is running:

- **Swagger UI:** http://localhost:8000/docs
  - Interactive API documentation
  - Try API calls directly from browser

- **ReDoc:** http://localhost:8000/redoc
  - Alternative documentation format
  - More detailed descriptions

---

## Testing the API

### Using curl
```bash
# Health check
curl http://localhost:8000/health

# Test endpoint
curl http://localhost:8000/api/test

# Upload and analyze
curl -X POST http://localhost:8000/api/analyze \
  -F "file=@data/supermarket_sales.csv"
```

### Using Python
```python
import requests

# Upload file
url = "http://localhost:8000/api/analyze"
files = {"file": open("supermarket_sales.csv", "rb")}
response = requests.post(url, files=files)
data = response.json()
print(data)
```

### Using Postman
1. Create new POST request
2. URL: `http://localhost:8000/api/analyze`
3. Body → form-data
4. Key: `file` (select "File" type)
5. Value: Select your CSV file
6. Send

---

## Version History

### v1.0.0 (Current)
- Initial release
- Basic CSV analysis
- Sales aggregations
- Dataset preview

### Future Versions
- v1.1.0: Add authentication
- v1.2.0: Add data export
- v1.3.0: Add historical data comparison
