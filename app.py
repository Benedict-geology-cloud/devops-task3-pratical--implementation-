from flask import Flask, jsonify, request
import os
app = Flask(__name__)
tasks = [{"id": 1, "title": "Deploy app to EC2", "status": "done"}]

@app.route('/')
def home():
    return jsonify({"project": "DevOps Task 3 - Task Manager API", "status": "running", "version": "1.0"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()
    new_task = {"id": len(tasks)+1, "title": data.get("title"), "status": "pending"}
    tasks.append(new_task)
    return jsonify(new_task), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
