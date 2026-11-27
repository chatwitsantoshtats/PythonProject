import json
import os
from pathlib import Path
from flask import Flask, jsonify, request
import pytest
from app import app

file_path = Path(__file__).resolve().parents[2] / "config" / "equipement.json"
with open(file_path,"r") as f:
    equipment = json.load(f)
    app = Flask(__name__)

@app.get("/api/equipement")
def get_equipment():
    return jsonify(list(equipment.values())),200

if __name__=="main":
    app.run(port=6000,debug =False)