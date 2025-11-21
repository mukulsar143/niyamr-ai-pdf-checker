# NIYAMR AI - PDF Checker (Full Stack)

# NIYAMR AI – PDF Compliance Checker (Full-Stack)

A simple full-stack application that:
- Uploads a PDF
- Accepts 3 user-defined rules
- Checks each rule using an LLM (Groq)
- Returns PASS/FAIL + evidence + reasoning + confidence

---

## 🏗 Tech Stack

### Backend
- FastAPI
- Groq LLaMA 3.1 models (Free)
- PyPDF2
- Python 3.10+

### Frontend
- React + Vite
- Axios

---

# 🚀 Setup Instructions

## 1. Clone Repo



## How to run

### Backend
1. Create and activate a Python virtual environment (recommended)
   ```
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate    # Windows
   ```
2. Install dependencies
   ```
   pip install -r backend/requirements.txt
   ```
3. Put your GROQ API key into `backend/.env`:
   ```
   GROQ_API_KEY=your_api_key_here
   ```
4. Run the backend:
   ```
   cd backend
   uvicorn main:app --reload  
   ```   
   
### Frontend   
1. Install Node.js (https://nodejs.org) if not installed.
2. Install frontend dependencies:
   ```
   cd frontend
   npm install
   ```
3. Start the frontend:
   ```
   npm run dev
   ```
4. Open http://localhost:5173

## Notes
- The backend uses the OpenAI ChatCompletion endpoint; model name can be changed in `backend/llm_checker.py`.
- This project is intentionally simple for a 48-hour assignment.
   