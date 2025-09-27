from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

quotes = {
    "happy": [
        "Happiness is not something ready made. It comes from your own actions.",
        "The purpose of our lives is to be happy.",
        "Smile, because happiness looks good on you."
    ],
    "sad": [
        "Stars can’t shine without darkness.",
        "Tough times never last, but tough people do.",
        "Your sadness is temporary, just like the rain."
    ],
    "stressed": [
        "Relax. Breathe. You are stronger than you think.",
        "Don’t stress over things you can’t control.",
        "Take it one step at a time."
    ],
    "angry": [
        "For every minute you remain angry, you lose sixty seconds of peace of mind.",
        "Anger doesn’t solve anything, it builds nothing, but it can destroy everything.",
        "Stay calm, it’s the bravest response."
    ],
    "motivated": [
        "Don’t watch the clock; do what it does. Keep going.",
        "Success is not final, failure is not fatal: It is the courage to continue that counts.",
        "Push yourself, because no one else is going to do it for you."
    ]
}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/get_quote', methods=['POST'])
def get_quote():
    data = request.json
    mood = data.get("mood", "").lower() if data else ""

    if mood in quotes:
        return jsonify({"quote": random.choice(quotes[mood])})
    else:
        return jsonify({"quote": "Stay positive and keep moving forward 🚀"})

if __name__ == "__main__":
    app.run(debug=True)
