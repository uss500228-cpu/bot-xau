from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/trade', methods=['POST'])
def trade():
    data = request.json
    print("Signal masuk:", data)
    return jsonify({"status": "ok"})

app.run(host="0.0.0.0", port=10000)
