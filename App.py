from flask import Flask, jsonify, render_template
from flask_cors import CORS
import random

app = Flask(_name_)
CORS(app)

affirmations = [
    "You are capable of amazing things.",
    "Believe in yourself and all that you are.",
    "Every day is a new opportunity to grow.",
    "You are stronger than you think.",
]
tips = [
    "Take deep breaths to reduce stress.",
    "Stay hydrated for better concentration.",
    "Break tasks into smaller steps.",
    "Take short breaks to recharge your mind.",
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/affirmation')
def get_affirmation():
    return jsonify({"affirmation": random.choice(affirmations)})

@app.route('/api/tip')
def get_tip():
    return jsonify({"tip": random.choice(tips)})
if _name_ == '_main_':
    app.run(debug=True)


