from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "student_performance_tuned.pkl")
model = joblib.load(MODEL_PATH)

# Dataset averages for comparison
AVERAGES = {
    "hours_studied": 4.99,
    "previous_scores": 69.45,
    "sleep_hours": 6.53,
    "papers_practiced": 4.58,
    "performance_index": 55.22
}

def get_tips(score, hours, prev_scores, sleep, papers, extracurricular):
    tips = []

    if hours < 4:
        tips.append({"icon": "📖", "text": "Try studying at least 4–5 hours daily — it's the #1 predictor of performance."})
    elif hours >= 7:
        tips.append({"icon": "🔥", "text": "Great study hours! Make sure quality matches quantity — avoid passive re-reading."})

    if sleep < 6:
        tips.append({"icon": "😴", "text": "You're sleep-deprived. Getting 7–8 hours can improve memory consolidation significantly."})
    elif sleep > 8:
        tips.append({"icon": "⏰", "text": "You sleep a lot. Ensure you're also putting in enough focused study time."})

    if papers < 3:
        tips.append({"icon": "📝", "text": "Practice more sample papers — students who practice 5+ papers score noticeably higher."})
    elif papers >= 6:
        tips.append({"icon": "✅", "text": "Excellent paper practice! You're building strong exam stamina."})

    if prev_scores < 50:
        tips.append({"icon": "🎯", "text": "Focus on fundamentals and weak topics. Consistent daily revision helps bridge gaps."})
    elif prev_scores >= 80:
        tips.append({"icon": "⭐", "text": "Strong previous scores! Maintain consistency and focus on staying stress-free."})

    if extracurricular == 0:
        tips.append({"icon": "🏃", "text": "Consider light extracurricular activities — they reduce stress and improve focus."})

    if score >= 85:
        tips.append({"icon": "🏆", "text": "Outstanding performance predicted! Keep your current habits and stay consistent."})
    elif score < 40:
        tips.append({"icon": "💪", "text": "There's significant room to grow. Small daily improvements compound quickly."})

    return tips[:3]  # return top 3 tips


def get_percentile(score):
    """Rough percentile estimate based on dataset distribution"""
    if score >= 90: return 95
    if score >= 80: return 82
    if score >= 70: return 67
    if score >= 60: return 51
    if score >= 50: return 36
    if score >= 40: return 22
    return 10


@app.route("/")
def index():
    return render_template("index.html", averages=AVERAGES)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        hours_studied    = float(data["hours_studied"])
        previous_scores  = float(data["previous_scores"])
        extracurricular  = 1 if data["extracurricular"] == "Yes" else 0
        sleep_hours      = float(data["sleep_hours"])
        papers_practiced = float(data["papers_practiced"])

        features = pd.DataFrame([{
            "Hours Studied": hours_studied,
            "Previous Scores": previous_scores,
            "Extracurricular Activities": extracurricular,
            "Sleep Hours": sleep_hours,
            "Sample Question Papers Practiced": papers_practiced
        }])

        prediction = model.predict(features)[0]
        score = round(float(prediction), 2)
        score = max(10.0, min(100.0, score))  # clamp to valid range

        # Grade
        if score >= 85:
            grade, emoji, color = "Excellent", "🏆", "#4affa5"
        elif score >= 70:
            grade, emoji, color = "Good", "🎯", "#7c6aff"
        elif score >= 55:
            grade, emoji, color = "Average", "📚", "#ffd166"
        else:
            grade, emoji, color = "Needs Improvement", "💪", "#ff6a9b"

        # Comparison vs average
        avg_score = AVERAGES["performance_index"]
        diff = round(score - avg_score, 1)
        diff_text = f"+{diff}" if diff >= 0 else str(diff)

        percentile = get_percentile(score)

        tips = get_tips(score, hours_studied, previous_scores, sleep_hours, papers_practiced, extracurricular)

        # Input vs average comparisons
        comparisons = {
            "hours":  round(hours_studied - AVERAGES["hours_studied"], 1),
            "scores": round(previous_scores - AVERAGES["previous_scores"], 1),
            "sleep":  round(sleep_hours - AVERAGES["sleep_hours"], 1),
            "papers": round(papers_practiced - AVERAGES["papers_practiced"], 1),
        }

        return jsonify({
            "success": True,
            "score": score,
            "grade": grade,
            "emoji": emoji,
            "color": color,
            "diff_from_avg": diff_text,
            "percentile": percentile,
            "tips": tips,
            "comparisons": comparisons
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
