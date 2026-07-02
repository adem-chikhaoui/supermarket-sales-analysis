# ⚡ Quick Start Guide

Get your Sales Analyzer SaaS up and running in 5 minutes!

## 🎯 Prerequisites

Make sure you have installed:
- ✅ **Python 3.8+** - [Download](https://www.python.org/downloads/)
- ✅ **Node.js 18+** - [Download](https://nodejs.org/)
- ✅ **npm** (comes with Node.js)

Verify installations:
```bash
python --version
node --version
npm --version
```

---

## 🚀 Installation Steps

### Step 1: Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment (Windows)
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Frontend Setup (2 minutes)

Open a **NEW terminal** window:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install
```

---

## ▶️ Running the Application

### Option A: Using the Quick Start Script (Windows)

Double-click `start.bat` in the root directory.

This will automatically:
- Start the backend on port 8000
- Start the frontend on port 5173
- Open in two separate terminal windows

### Option B: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
python run.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

---

## 🌐 Access the Application

Once both servers are running:

- **Frontend Dashboard**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

---

## 🧪 Test It Out

1. Open http://localhost:5173 in your browser
2. Click "Browse Files" or drag and drop the CSV file
3. Use the sample file: `data/supermarket_sales.csv`
4. Click "🚀 Analyze Now"
5. View your analytics dashboard!

---

## ✅ Expected Results

You should see:
- **3 KPI cards** showing Total Revenue, Transactions, and Rating
- **Bar chart** of sales by city
- **Bar chart** of sales by product line
- **Pie chart** of payment methods
- **Data table** with preview of your CSV

---

## ❌ Troubleshooting

### Backend Issues

**"No module named 'fastapi'"**
```bash
cd backend
pip install -r requirements.txt
```

**"Port 8000 already in use"**
```bash
# Kill the process using port 8000, or change the port in run.py
```

### Frontend Issues

**"Cannot find module 'vue'"**
```bash
cd frontend
npm install
```

**"Port 5173 already in use"**
```bash
# Change port in vite.config.js
```

**CORS Error in Browser**
- Make sure backend is running on http://localhost:8000
- Check browser console for exact error

---

## 📁 Project Structure Overview

```
supermarket-sales-analysis/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── services/    # Business logic
│   │   └── models/      # Data models
│   └── run.py           # Start backend
│
├── frontend/            # Vue.js frontend
│   ├── src/
│   │   ├── components/  # Vue components
│   │   └── services/    # API client
│   └── package.json
│
├── data/                # CSV files
└── start.bat           # Quick start script
```

---

## 🔄 Stop the Servers

- Press `Ctrl + C` in each terminal window
- Or close the terminal windows

---

## 📚 Next Steps

- Read the full [SETUP.md](SETUP.md) for detailed setup
- Check [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API details
- See [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system
- Review [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment

---

## 🆘 Still Having Issues?

1. **Check both terminals** for error messages
2. **Open browser console** (F12) to see frontend errors
3. **Verify installations** of Python and Node.js
4. **Review logs** in the terminal windows
5. **Check the SETUP.md** for detailed troubleshooting

---

## 🎉 Success Checklist

- [ ] Backend running on port 8000
- [ ] Frontend running on port 5173
- [ ] Can access http://localhost:5173
- [ ] Can upload CSV file
- [ ] Dashboard shows charts and data
- [ ] No errors in browser console

---

## 💡 Pro Tips

- Keep both terminal windows open while using the app
- Use the sample CSV in `data/` folder for testing
- Check the API docs at http://localhost:8000/docs
- Use browser DevTools (F12) to debug issues

---

**Happy Analyzing! 📊**
