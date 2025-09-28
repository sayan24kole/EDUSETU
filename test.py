from flask import Flask, render_template_string, request, redirect, url_for, session
import random, os

app = Flask(__name__)
app.secret_key = "supersecretkey"

QUESTION_FILE = "question.txt"

def load_sentences():
    if os.path.exists(QUESTION_FILE):
        with open(QUESTION_FILE, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    return []

def make_question(sentence):
    words = sentence.split()
    candidates = [w for w in words if len(w) > 5]
    if not candidates:
        return sentence, None, sentence
    target = random.choice(candidates)
    masked_words = [("_" * len(w) if w == target else w) for w in words]
    masked_sentence = " ".join(masked_words)
    return masked_sentence, target, sentence


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        num = int(request.form["num"])
        sentences = load_sentences()
        if num > len(sentences):
            num = len(sentences)
        selected = random.sample(sentences, num)
        session["questions"] = selected
        session["current"] = 0
        session["score"] = 0
        return redirect(url_for("quiz"))
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
      <title>Quiz Home</title>
      <style>
        body {
          font-family: 'Segoe UI', sans-serif;
          background: linear-gradient(135deg, #1e1e2f, #121212);
          color: #fff;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          margin: 0;
        }
        .card {
          background: rgba(255,255,255,0.08);
          padding: 30px 40px;
          border-radius: 16px;
          box-shadow: 0 8px 25px rgba(0,0,0,0.4);
          text-align: center;
          animation: fadeIn 1s ease;
        }
        h2 { color: #ff7043; margin-bottom: 20px; }
        input, button {
          padding: 12px;
          border-radius: 8px;
          border: none;
          margin-top: 10px;
          font-size: 16px;
        }
        input {
          width: 100%;
          background: rgba(255,255,255,0.1);
          color: #fff;
        }
        button {
          background: linear-gradient(135deg, #ff7043, #ff5722);
          color: #fff;
          cursor: pointer;
          transition: transform 0.2s;
        }
        button:hover { transform: scale(1.05); }
        @keyframes fadeIn { from {opacity:0;} to {opacity:1;} }
      </style>
    </head>
    <body>
      <div class="card">
        <h2> Welcome to the Fill-in-the-Blank Quiz</h2>
        <form method="POST">
          <label>How many questions do you want?</label><br>
          <input type="number" name="num" min="1" required>
          <br><br>
          <button type="submit">Start Quiz </button>
        </form>
      </div>
    </body>
    </html>
    """)

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "questions" not in session:
        return redirect(url_for("home"))

    current = session["current"]
    sentences = session["questions"]

    if request.method == "POST":
        answer = request.form["answer"].strip()
        correct = session["answer"]
        if answer.lower() == correct.lower():
            session["score"] += 1
        session["current"] += 1
        if session["current"] >= len(sentences):
            return redirect(url_for("result"))
        return redirect(url_for("quiz"))

    sentence = sentences[current]
    masked, target, original = make_question(sentence)
    session["answer"] = target

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
      <title>Quiz</title>
      <style>
        body {
          font-family: 'Segoe UI', sans-serif;
          background: linear-gradient(135deg, #1e1e2f, #121212);
          color: #fff;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          margin: 0;
        }
        .card {
          background: rgba(255,255,255,0.08);
          padding: 30px 40px;
          border-radius: 16px;
          box-shadow: 0 8px 25px rgba(0,0,0,0.4);
          text-align: center;
          animation: fadeIn 1s ease;
          width: 500px;
        }
        h2 { color: #ff7043; margin-bottom: 20px; }
        p { font-size: 18px; margin-bottom: 20px; }
        input, button {
          padding: 12px;
          border-radius: 8px;
          border: none;
          margin-top: 10px;
          font-size: 16px;
        }
        input {
          width: 100%;
          background: rgba(255,255,255,0.1);
          color: #fff;
        }
        button {
          background: linear-gradient(135deg, #43e97b, #38f9d7);
          color: #000;
          cursor: pointer;
          transition: transform 0.2s;
        }
        button:hover { transform: scale(1.05); }
        @keyframes fadeIn { from {opacity:0;} to {opacity:1;} }
      </style>
    </head>
    <body>
      <div class="card">
        <h2>Question {{num}} of {{total}}</h2>
        <form method="POST">
          <p>{{masked}}</p>
          <input type="text" name="answer" placeholder="Type your answer..." required>
          <br><br>
          <button type="submit">Submit </button>
        </form>
      </div>
    </body>
    </html>
    """, masked=masked, num=current+1, total=len(sentences))


@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(session.get("questions", []))
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
      <title>Result</title>
      <style>
        body {
          font-family: 'Segoe UI', sans-serif;
          background: linear-gradient(135deg, #1e1e2f, #121212);
          color: #fff;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          margin: 0;
        }
        .card {
          background: rgba(255,255,255,0.1);
          padding: 40px 50px;
          border-radius: 20px;
          box-shadow: 0 8px 25px rgba(0,0,0,0.4);
          text-align: center;
          animation: popIn 0.8s ease;
        }
        h2 { color: #43e97b; font-size: 28px; margin-bottom: 20px; }
        p { font-size: 20px; margin-bottom: 20px; }
        a {
          display: inline-block;
          padding: 12px 20px;
          border-radius: 8px;
          background: linear-gradient(135deg, #ff7043, #ff5722);
          color: #fff;
          text-decoration: none;
          font-weight: 600;
          transition: transform 0.2s;
        }
        a:hover { transform: scale(1.05); }
        @keyframes popIn {
          0% { transform: scale(0.5); opacity: 0; }
          100% { transform: scale(1); opacity: 1; }
        }
      </style>
    </head>
    <body>
      <div class="card">
        <h2> Quiz Finished! </h2>
        <p>Your score: <strong>{{score}}</strong> / {{total}}</p>
        {% if score == total %}
          <p> Perfect! You nailed it!</p>
        {% elif score > total/2 %}
          <p> Great job, keep it up!</p>
        {% else %}
          <p> Don’t worry, practice makes perfect!</p>
        {% endif %}
        <a href="{{ url_for('home') }}">Play Again </a>
      </div>
    </body>
    </html>
    """, score=score, total=total)

if __name__ == "__main__":
    app.run(port=4000, debug=True)

