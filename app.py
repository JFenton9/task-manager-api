from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory task store
tasks = {}
task_id_counter = 1

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks), 200

@app.route('/tasks', methods=['POST'])
def create_task():
    global task_id_counter
    data = request.json
    if not data or 'title' not in data:
        return jsonify({"error": "Task must include a title"}), 400

    task_id = task_id_counter
    tasks[task_id] = {"id": task_id, "title": data['title']}
    task_id_counter += 1

    return jsonify(tasks[task_id]), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404

    data = request.json
    if not data or 'title' not in data:
        return jsonify({"error": "Task must include a title"}), 400

    tasks[task_id]["title"] = data['title']
    return jsonify(tasks[task_id]), 200

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    if task_id not in tasks:
        return jsonify({"error": "Task not found"}), 404

    del tasks[task_id]
    return jsonify({"message": "Task deleted"}), 200

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
