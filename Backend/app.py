from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

MAX_CAPACITY = 10
people_count = 0  # initial count

@app.route("/status", methods=["GET"])
def get_status():
    global people_count
    return jsonify({
        "count": people_count,
        "max_capacity": MAX_CAPACITY,
        "alarm": people_count > MAX_CAPACITY
    })

# optional: endpoint to add people
@app.route("/add", methods=["POST"])
def add_people():
    global people_count
    data = request.json
    people_count += data.get("num", 0)
    return jsonify({"count": people_count})

# optional: endpoint to remove people
@app.route("/remove", methods=["POST"])
def remove_people():
    global people_count
    data = request.json
    people_count -= data.get("num", 0)
    if people_count < 0:
        people_count = 0
    return jsonify({"count": people_count})

if __name__ == "__main__":
    app.run(debug=True)
