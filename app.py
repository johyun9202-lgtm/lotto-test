from flask import Flask, render_template_string
import random
import os
app = Flask(__name__)

@app.route("/")
def index():
    numbers = sorted(random.sample(range(1, 46), 6))
    return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>로또 번호 생성기</title>
            <style>
                body { font-family: Arial, sans-serif; text-align: center; padding: 50px; }
                h1 { color: #2c3e50; }
                .numbers { font-size: 30px; margin: 20px; }
                .ball {
                    display: inline-block;
                    width: 50px; height: 50px;
                    border-radius: 50%;
                    background: #3498db;
                    color: white;
                    line-height: 50px;
                    margin: 5px;
                    font-weight: bold;
                }
                a {
                    display: inline-block;
                    margin-top: 20px;
                    padding: 10px 20px;
                    background: #2ecc71;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                }
                a:hover { background: #27ae60; }
            </style>
        </head>
        <body>
            <h1>오늘의 로또 번호</h1>
            <div class="numbers">
                {% for n in numbers %}
                    <div class="ball">{{ n }}</div>
                {% endfor %}
            </div>
            <a href="/">다시 뽑기</a>
        </body>
        </html>
    """, numbers=numbers)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
