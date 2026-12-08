from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"

@app.route("/about")
def about():
    return "Simple Flask app on Ubuntu + VS Code."

if __name__ == "__main__":
    app.run(debug=True)   