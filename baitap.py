from flask import Flask
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

@app.route('/')
def home():
    return'''
    <h1> Lesson 11 Demo: Flask + .env + Git + Ngrok</h1> <br>
    <a href='/hello'>hello</a>
    '''
@app.route("/hello")
def hello():
    return 'hello cảnh'
@app.route("/config")
def config():
    secret = os.getenv("SECRET_KEY", "(not set)")
    port = os.getenv ('PORT ','5000')
    return f"SECRET_KEY={secret}"
if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)