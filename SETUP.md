# 🚀 Sales Analyzer SaaS - Complete Setup Guide

## Step-by-Step Installation

### 1️⃣ Backend Setup (FastAPI)

#### Windows

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python run.py
```

#### macOS/Linux

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python run.py
```

**Expected Output:**
```
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Verify Backend:**
- Open browser: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

### 2️⃣ Frontend Setup (Vue.js)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

**Expected Output:**
```
  VITE v5.0.12  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Verify Frontend:**
- Open browser: http://localhost:5173
- You should see the upload interface

---

### 3️⃣ Test the Application

1. **Start Backend** (in one terminal):
```bash
cd backend
python run.py
```

2. **Start Frontend** (in another terminal):
```bash
cd frontend
npm run dev
```

3. **Upload Test File**:
   - Go to http://localhost:5173
   - Upload the CSV file from `data/supermarket_sales.csv`
   - View the analytics dashboard

---

## 🔍 Troubleshooting

### Backend Issues

**Error: `No module named 'fastapi'`**
```bash
pip install -r requirements.txt
```

**Error: `Port 8000 already in use`**
```bash
# Change port in run.py
# Or kill the process using port 8000
```

**Error: `pandas module not found`**
```bash
pip install pandas
```

### Frontend Issues

**Error: `Cannot find module 'vue'`**
```bash
npm install
```

**Error: `Port 5173 already in use`**
- Change port in `vite.config.js`

**Error: `CORS policy blocked`**
- Make sure backend is running on port 8000
- Check CORS settings in `backend/app/main.py`

---

## 🎯 Quick Test Commands

### Test Backend API (using curl)
```bash
curl http://localhost:8000/health
```

### Test File Upload
```bash
curl -X POST http://localhost:8000/api/analyze \
  -F "file=@data/supermarket_sales.csv"
```

---

## 📦 Dependencies

### Backend
- fastapi==0.109.0
- uvicorn==0.27.0
- pandas==2.2.0
- python-multipart==0.0.6

### Frontend
- vue==3.4.15
- axios==1.6.5
- chart.js==4.4.1
- vue-chartjs==5.3.0
- tailwindcss==3.4.1

---

## ✅ Success Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:5173
- [ ] Can access API docs at http://localhost:8000/docs
- [ ] Can upload CSV file
- [ ] Dashboard displays charts and data
- [ ] No CORS errors in browser console

---

## 🚀 Next Steps

1. Customize the dashboard styling
2. Add more chart types
3. Implement data export feature
4. Add user authentication
5. Deploy to production

---

## 📞 Need Help?

If you encounter any issues:
1. Check the terminal for error messages
2. Open browser console (F12) for frontend errors
3. Review the troubleshooting section above
4. Check that both servers are running simultaneously
