from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Research Backend is running"

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}

    name = data.get("participant_name", "").strip()
    code = data.get("test_code", "").strip()
    consent = data.get("consent")

    if not name or not code or consent is not True:
        return jsonify({"error": "Invalid submission"}), 400

    print("Participant:", name)
    print("Test code:", code)

    return jsonify({"message": "Test received successfully"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
