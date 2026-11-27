from flask import Flask, jsonify, request
app=Flask(__name__)

equipment = {
    101:{
        "id":101,
        "name": "flight control unit",
        "type":"FCU",
        "status":"operational",
    },
    102:{
    "id":101,
    "name": "navigation system",
    "type":"NS",
    "status":"operational",
    }
}

@app.get("/api/equipement")
def get_equipment():
    return jsonify(list(equipment.values())),200

if __name__=="main":
    app.run(port=5001,debug =False)