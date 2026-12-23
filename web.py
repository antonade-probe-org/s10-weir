"""Small page for the gate schedule."""
from flask import Flask, request

app = Flask(__name__)


@app.route("/schedule")
def show_schedule():
    rule = request.args.get("rule", "")
    return str(eval(rule))
