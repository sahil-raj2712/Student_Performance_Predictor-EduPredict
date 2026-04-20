# Student Performance Predictor — Flask App

## Project Structure
```
flask_app/
├── app.py                          # Flask backend
├── requirements.txt                # Dependencies
├── student_performance_tuned.pkl   # ← Copy your saved model here
└── templates/
    └── index.html                  # Frontend UI
```

## Setup & Run

### 1. Copy your trained model
```bash
cp Mini_Project_Final/student_performance_tuned.pkl flask_app/
```

### 2. Install dependencies
```bash
cd flask_app
pip install -r requirements.txt
```

### 3. Run the app
```bash
python app.py
```

Open your browser at: **http://127.0.0.1:5000**

---

## API Reference

### `POST /predict`
**Request body (JSON):**
```json
{
  "hours_studied": 6,
  "previous_scores": 75,
  "extracurricular": "Yes",
  "sleep_hours": 7,
  "papers_practiced": 4
}
```

**Response:**
```json
{
  "success": true,
  "score": 72.45,
  "grade": "Good",
  "emoji": "🎯"
}
```

### Grade Scale
| Score    | Grade             |
|----------|-------------------|
| ≥ 85     | 🏆 Excellent       |
| 70 – 84  | 🎯 Good            |
| 55 – 69  | 📚 Average         |
| < 55     | 💪 Needs Improvement |
