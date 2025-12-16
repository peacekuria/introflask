
# Import required libraries for Flask and generating unique IDs
from flask import Flask, jsonify, request
import uuid

# Create Flask app instance
app = Flask(__name__)

# In-memory storage for todos (list to hold todo items)
todos = []

# GET /todos - Retrieve all todos
@app.route('/todos')
def get_todos():
    return jsonify(todos)

# GET /todos/<id> - Retrieve a specific todo by ID
@app.route('/todos/<todo_id>')
def get_todo(todo_id):
    # Find todo with matching ID
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return '', 404  # Not found
    return jsonify(todo)

# POST /todos - Create a new todo
@app.route('/todos', methods=['POST'])
def create_todo():
    # Get JSON data from request
    data = request.get_json()
    
    # Create new todo with unique ID and provided data
    todo = {
        'id': str(uuid.uuid4()),  # Generate unique ID
        'title': data['title'],   # Required field
        'description': data.get('description', ''),  # Optional, defaults to empty string
        'completed': data.get('completed', False)   # Optional, defaults to False
    }
    
    # Add new todo to the list
    todos.append(todo)
    return jsonify(todo), 201  # Return created todo with 201 status

# PUT /todos/<id> - Update an existing todo
@app.route('/todos/<todo_id>', methods=['PUT'])
def update_todo(todo_id):
    # Find todo with matching ID
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return '', 404  # Not found
    
    # Update todo with new data from request
    todo.update(request.get_json())
    return jsonify(todo)

# DELETE /todos/<id> - Delete a todo by ID
@app.route('/todos/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    # Remove todo with matching ID from the list
    todos = [t for t in todos if t['id'] != todo_id]
    return '', 200  # Success

# Run the app when script is executed directly
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Start development server
