# 📊 Sales Analyzer SaaS

A full-stack SaaS web application for analyzing supermarket sales data. Upload CSV files and get instant analytics and visualizations.

## 🚀 Features

- **CSV Upload**: Drag & drop or browse to upload sales data
- **Real-time Analytics**: Instant processing and analysis
- **Interactive Dashboard**: 
  - KPI cards (Total Revenue, Transactions, Average Rating)
  - Sales by City (Bar Chart)
  - Sales by Product Line (Bar Chart)
  - Payment Methods Distribution (Pie Chart)
  - Dataset Preview Table

## 🛠️ Tech Stack

### Frontend
- **Vue.js 3** - Progressive JavaScript framework
- **Vite** - Fast build tool
- **TailwindCSS** - Utility-first CSS framework
- **Chart.js** - Chart library
- **Axios** - HTTP client

### Backend
- **FastAPI** - Modern Python web framework
- **Pandas** - Data analysis library
- **Uvicorn** - ASGI server

## 📁 Project Structure

```
supermarket-sales-analysis/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes.py          # API endpoints
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py         # Pydantic models
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── analyzer.py        # Data analysis logic
│   │   ├── __init__.py
│   │   └── main.py                # FastAPI app
│   ├── requirements.txt
│   ├── run.py
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── charts/
│   │   │   │   ├── BarChart.vue
│   │   │   │   └── PieChart.vue
│   │   │   ├── Dashboard.vue
│   │   │   ├── FileUpload.vue
│   │   │   ├── KPICard.vue
│   │   │   ├── ChartCard.vue
│   │   │   └── DataTable.vue
│   │   ├── services/
│   │   │   └── api.js             # API client
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
│
├── data/                           # Sample CSV files
├── notebooks/                      # Jupyter notebooks
└── README.md
```

## 🏃 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the backend:
```bash
python run.py
```

Backend will start at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run development server:
```bash
npm run dev
```

Frontend will start at: `http://localhost:5173`

## 📡 API Endpoints

### `POST /api/analyze`
Upload CSV file and get analysis results

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: CSV file

**Response:**
```json
{
  "total_revenue": 123456.78,
  "total_transactions": 1000,
  "average_rating": 8.5,
  "sales_by_city": {
    "Yangon": 45000.0,
    "Naypyitaw": 40000.0,
    "Mandalay": 38456.78
  },
  "sales_by_product_line": {
    "Health and beauty": 25000.0,
    "Electronics": 30000.0,
    ...
  },
  "payment_methods": {
    "Cash": 350,
    "Credit card": 330,
    "Ewallet": 320
  },
  "dataset_preview": [...],
  "dataset_info": {
    "total_rows": 1000,
    "total_columns": 17,
    "columns": [...]
  }
}
```

### `GET /api/test`
Test endpoint to verify API is working

### `GET /health`
Health check endpoint

## 🧪 Testing

### Test Backend API
```bash
# Using curl
curl -X POST http://localhost:8000/api/analyze \
  -F "file=@data/supermarket_sales.csv"

# Or visit http://localhost:8000/docs for Swagger UI
```

### Test Frontend
1. Start both backend and frontend
2. Navigate to `http://localhost:5173`
3. Upload a CSV file from the `data/` folder
4. View the analytics dashboard

## 📊 Sample Data Format

Your CSV should contain these columns:
- Invoice ID
- Branch
- City
- Customer type
- Gender
- Product line
- Unit price
- Quantity
- Sales
- Date
- Payment
- Rating

Sample data is available in the `data/` folder.

## 🎨 Screenshots

### Upload Interface
Beautiful drag & drop interface with file browser

### Analytics Dashboard
- KPI cards showing key metrics
- Interactive charts
- Data preview table

## 🚢 Production Build

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm run build
```

Build output will be in `frontend/dist/`

## 🔧 Configuration

### Backend
Edit `.env` file in backend directory:
```
HOST=0.0.0.0
PORT=8000
ENVIRONMENT=production
```

### Frontend
Edit `vite.config.js` to change port or proxy settings

## 📝 License

MIT License

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or support, please open an issue on GitHub.
Data analysis project using Python, Pandas, Matplotlib and Seaborn.
# 🛒 Supermarket Sales Analysis

## 📌 Project Overview
This project analyzes supermarket sales data to understand customer behavior, product performance, and sales trends using Python.

## 📊 Dataset
The dataset contains information about supermarket transactions including:
- Branch and city
- Product lines
- Sales and quantity
- Payment methods
- Customer ratings

## 🎯 Objectives
- Analyze total sales and revenue
- Identify best-selling product lines
- Compare sales across cities
- Understand customer payment preferences
- Analyze customer satisfaction (ratings)

## 🛠️ Tools Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 📈 Key Insights
- Sales differ between cities
- Certain product lines generate higher revenue
- Cash / card / e-wallet usage varies
- Customer ratings are generally positive

## 📊 Visualizations
The project includes:
- Sales distribution
- Sales by product line
- Sales by city
- Payment methods distribution
- Customer rating analysis

## 🚀 Conclusion
This analysis helps understand business performance and customer behavior in a supermarket setting.