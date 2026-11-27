
import json
from pathlib import Path

from flask import Flask, jsonify

file_path = Path(__file__).resolve().parents[2] / "config" / "equipement.json"
with file_path.open("r", encoding="utf-8") as f:
    equipment = json.load(f)

app = Flask(__name__)


@app.get("/api/equipment")
def get_equipment():
    return jsonify(list(equipment.values())), 200


@app.get("/api/equipment/<int:equipment_id>")
def get_equipment_by_id(equipment_id):
    equipment_item = equipment.get(str(equipment_id))
    if equipment_item:
        return jsonify(equipment_item), 200
    return jsonify({"error": "Equipment not found"}), 404


if __name__ == "__main__":
    app.run(port=5001, debug=False)