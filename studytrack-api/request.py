import requests

base_url = "http://127.0.0.1:8000"


# 1. CREATE A TASK

task_data = {"title": "Learn FastAPI", "description": "Build my first API project"}

response = requests.post(f"{base_url}/tasks", json=task_data)

print("Create Task:")
print(response.json())


# Get the ID of the newly created task

task_id = response.json()["id"]


# 2. GET ALL TASKS

response = requests.get(f"{base_url}/tasks")

print("\nAll Tasks:")
print(response.json())


# 3. GET ONE TASK

response = requests.get(f"{base_url}/tasks/{task_id}")

print("\nOne Task:")
print(response.json())


# 4. UPDATE A TASK

updated_data = {
    "title": "Learn FastAPI",
    "description": "My first API project is running",
    "completed": True,
}

response = requests.put(f"{base_url}/tasks/{task_id}", json=updated_data)

print("\nUpdated Task:")
print(response.json())


# 5. DELETE A TASK

response = requests.delete(f"{base_url}/tasks/{task_id}")

print("\nDeleted Task:")
print(response.json())
