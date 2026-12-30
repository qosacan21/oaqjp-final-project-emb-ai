"""Flask server for the Emotion Detection application."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Final Project")

@app.route("/")
def index():
    """Render the home page."""
    return render_template("index.html")


@app.route("/emotionDetector", methods=["GET"])
def emotion():
    """Analyze the submitted text for emotions."""
    input_text = request.args.get("textToAnalyze")

    if input_text is None:
        return {"message": "Invalid text! Please try again!"}

    try:
        response = emotion_detector(input_text)[0]
        return response
    except (KeyError, TypeError, ValueError):
        return {"message": "Invalid text! Please try again!"}

if __name__ == "__main__":
    app.run(port=5000)
