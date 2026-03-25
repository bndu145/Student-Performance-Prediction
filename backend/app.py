from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def predict_model(data):
    return sum(data)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['features']
    result = predict_model(data)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)