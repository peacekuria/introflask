
# Import required libraries for HTTP requests and timing
import requests
import time

# Base URL for the Flask API server
BASE_URL = "http://localhost:5001"

def test_api():
    """Test all CRUD operations for the Todo API"""
    print("Testing Todo API...")
    time.sleep(1)  # Wait a moment for server to be ready
    
    # Test 1: GET /todos - Retrieve all todos
    print("1. GET /todos")
    print(requests.get(f"{BASE_URL}/todos").json())
    
    # Test 2: POST /todos - Create a new todo
    print("\n2. POST /todos")
    todo = requests.post(f"{BASE_URL}/todos", json={
        "title": "Learn Flask",
        "description": "Study framework",
        "completed": False
    }).json()
    todo_id = todo['id']  # Store the ID for later tests
    print(todo)
    
    # Test 3: GET specific todo - Retrieve the created todo
    print(f"\n3. GET /todos/{todo_id}")
    print(requests.get(f"{BASE_URL}/todos/{todo_id}").json())
    
    # Test 4: PUT update - Update the todo's completed status
    print(f"\n4. PUT /todos/{todo_id}")
    print(requests.put(f"{BASE_URL}/todos/{todo_id}", json={"completed": True}).json())
    
    # Test 5: DELETE - Remove the todo
    print(f"\n5. DELETE /todos/{todo_id}")
    print(requests.delete(f"{BASE_URL}/todos/{todo_id}").status_code)
    
    print("\n✅ Tests complete!")

# Run tests when script is executed directly
if __name__ == "__main__":
    test_api()
