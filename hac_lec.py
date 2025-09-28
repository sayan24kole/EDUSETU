from flask import Flask, render_template_string, request, redirect, url_for
import os

app = Flask(__name__)

def generate_card(name, link):
    return f"""
        <div class="card">
            <h3>{name}</h3>
            <a href="{link}" target="_blank">See link</a>
        </div>
    """

def generate_html_start():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Lecture Center</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #121212;
                color: #fff;
                margin: 0;
                padding: 20px;
            }
            h1 {
                text-align: center;
                margin-bottom: 30px;
            }
            .container {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 20px;
            }
            .card {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                -webkit-backdrop-filter: blur(10px);
                border-radius: 12px;
                border: 1px solid rgba(255, 255, 255, 0.2);
                width: 250px;
                padding: 20px;
                text-align: center;
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            .card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 20px rgba(0,0,0,0.4);
            }
            .card a {
                display: inline-block;
                margin-top: 10px;
                padding: 8px 12px;
                background: #0077b5;
                color: #fff;
                text-decoration: none;
                border-radius: 6px;
                font-size: 14px;
                transition: background 0.3s ease;
            }
            .card a:hover {
                background: #005582;
            }
        </style>
    </head>
    <body>
        <h1>Chapters</h1>
        <div class="container">
    """

def generate_html_end():
    return """
        </div>
    </body>
    </html>
    """

@app.route("/", methods=["GET", "POST"])
def process_feedback():
    if request.method == "POST":
        topic = request.form["topic"]
        pdf = request.form["feedback"]

        card = generate_card(topic, pdf)

        if not os.path.exists("lecture.html"):
            with open("lecture.html", "w", encoding="utf-8") as f:
                f.write(generate_html_start() + card + generate_html_end())
        else:
            with open("lecture.html", "r", encoding="utf-8") as f:
                content = f.read()
            updated = content.replace("</div>\n    </body>", card + "\n        </div>\n    </body>")
            with open("lecture.html", "w", encoding="utf-8") as f:
                f.write(updated)

        return redirect(url_for("show_lectures"))

    # Render the form with polished UI
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <title>Add Topic</title>
      <style>
        body {
          margin: 0;
          height: 100vh;
          display: flex;
          justify-content: center;
          align-items: center;
          font-family: 'Segoe UI', Arial, sans-serif;
          background: linear-gradient(135deg, #1e1e2f, #121212);
        }
        form {
          background: rgba(255, 255, 255, 0.08);
          backdrop-filter: blur(12px);
          -webkit-backdrop-filter: blur(12px);
          padding: 30px 40px;
          border-radius: 16px;
          box-shadow: 0 8px 25px rgba(0,0,0,0.4);
          width: 350px;
          color: #fff;
          display: flex;
          flex-direction: column;
          gap: 18px;
        }
        h2 {
          margin: 0 0 10px;
          text-align: center;
          font-size: 22px;
          font-weight: 700;
          color: #ff7043;
        }
        label {
          font-weight: 600;
          font-size: 14px;
          margin-bottom: 6px;
          display: block;
        }
        input[type="text"] {
          width: 100%;
          padding: 10px 12px;
          border-radius: 8px;
          border: 1px solid rgba(255,255,255,0.3);
          background: rgba(255,255,255,0.1);
          color: #fff;
          font-size: 14px;
          transition: border 0.3s ease, box-shadow 0.3s ease;
        }
        input[type="text"]:focus {
          border-color: #ff7043;
          box-shadow: 0 0 6px rgba(255,112,67,0.6);
          outline: none;
        }
        button {
          padding: 12px;
          border: none;
          border-radius: 8px;
          background: linear-gradient(135deg, #ff7043, #ff5722);
          color: #fff;
          font-size: 16px;
          font-weight: 600;
          cursor: pointer;
          transition: all 0.3s ease;
        }
        button:hover {
          background: linear-gradient(135deg, #ff8a65, #ff7043);
          transform: translateY(-2px);
          box-shadow: 0 6px 14px rgba(0,0,0,0.3);
        }
      </style>
    </head>
    <body>
      <form method="POST">
        <h2>Add New Topic</h2>
        <div>
          <label for="topic">Topic Name</label>
          <input id="topic" type="text" name="topic" placeholder="Enter topic name" required>
        </div>
        <div>
          <label for="feedback">PDF Link</label>
          <input id="feedback" type="text" name="feedback" placeholder="Paste PDF URL" required>
        </div>
        <button type="submit">Submit</button>
      </form>
    </body>
    </html>
    """)

@app.route("/lectures")
def show_lectures():
    if os.path.exists("lecture.html"):
        with open("lecture.html", "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>No lectures yet</h1>"

if __name__ == "__main__":
    app.run(port=5050, debug=True)
