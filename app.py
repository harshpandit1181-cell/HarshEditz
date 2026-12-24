
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
    <title>Harsh Editz</title>
    </head>

    <body style="background:black;color:white;text-align:center">

    <h1 style="color:red">HARSH EDITZ</h1>

    <h2>Welcome to My Website</h2>

    <p>Professional Video Editor</p>

    <p>Instagram Reels | YouTube Shorts</p>

    <a href="https://www.instagram.com/harshh.0910_/">
    Contact Me
    </a>

    </body>
    </html>
    """

app.run(host="127.0.0.1", port=5000)
