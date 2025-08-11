from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Enable CORS for all routes

@app.route('/')
def home():
    return "Backend is running!"

@app.route('/api/hello')
def hello_world():
    return jsonify(message="Hello from the Backend API!")

@app.route('/api/data_summary')
def data_summary():
    # This is where you'll eventually load, process, and summarize your data
    # For now, let's return some dummy data
    dummy_data = {
        "total_records": 1000,
        "missing_values_count": 50,
        "outlier_count": 10,
        "status": "initial setup"
    }
    return jsonify(dummy_data)

if __name__ == '__main__':
    # Run the Flask app
    # debug=True allows for automatic reloading on code changes and provides a debugger
    app.run(debug=True, port=5000)