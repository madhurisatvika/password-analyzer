from flask import Flask, render_template, request
import re
import math
from datetime import datetime

app = Flask(__name__)

with open("wordlist.txt") as f:
    weak_passwords = [line.strip() for line in f]

def calculate_entropy(password):
    charset = 0
    if re.search("[a-z]", password): charset += 26
    if re.search("[A-Z]", password): charset += 26
    if re.search("[0-9]", password): charset += 10
    if re.search("[^a-zA-Z0-9]", password): charset += 32
    if charset == 0:
        return 0
    return round(len(password) * math.log2(charset), 2)

def analyze_strength(password):
    score = 0
    if len(password) >= 8: score += 1
    if re.search("[A-Z]", password): score += 1
    if re.search("[0-9]", password): score += 1
    if re.search("[^a-zA-Z0-9]", password): score += 1

    if score <= 1: return "Weak"
    elif score == 2: return "Moderate"
    else: return "Strong"

def dictionary_attack(password):
    return password in weak_passwords

@app.route("/", methods=["GET","POST"])
def index():
    result = None
    if request.method == "POST":
        password = request.form["password"]

        result = {
            "strength": analyze_strength(password),
            "entropy": calculate_entropy(password),
            "dict_attack": dictionary_attack(password),
            "time": round((94**len(password))/1000000,2)
        }
    return render_template("index.html", result=result)

app.run(debug=True)
