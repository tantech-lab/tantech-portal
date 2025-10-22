from flask import Flask, request, jsonify, render_template
import json, os

app = Flask(__name__, template_folder="templates", static_folder="static")

MEMBER_FILE = "members.json"

def load_members():
    if not os.path.exists(MEMBER_FILE):
        return []
    with open(MEMBER_FILE, "r") as f:
        return json.load(f)

def save_member(member):
    members = load_members()
    members.append(member)
    with open(MEMBER_FILE, "w") as f:
        json.dump(members, f, indent=2)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_member", methods=["POST"])
def add_member():
    data = request.get_json()
    save_member(data)
    return jsonify({"message": f"{data['name']} added successfully!"})

@app.route("/members")
def members():
    return jsonify(load_members())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
