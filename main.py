from flask import Flask, request, jsonify
import json

app = Flask(__name__)

def load_keys():
    with open("keys.json", "r") as f:
        return json.load(f)

def save_keys(keys):
    with open("keys.json", "w") as f:
        json.dump(keys, f)

@app.route("/validate", methods=["GET"])
def validate():
    key = request.args.get("key")
    keys = load_keys()

    if key in keys and not keys[key]["used"]:
        keys[key]["used"] = True
        save_keys(keys)
        return jsonify({"status": "valid"})
    elif key in keys:
        return jsonify({"status": "used"})
    else:
        return jsonify({"status": "invalid"})

app.run(host="0.0.0.0", port=8080)
