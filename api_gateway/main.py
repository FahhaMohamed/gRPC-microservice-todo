from fastapi import FastAPI
import grpc

from proto import todo_pb2, user_pb2, user_pb2_grpc
from proto import todo_pb2_grpc

app = FastAPI()

@app.get("/todos")
def get_todos():
    channel = grpc.insecure_channel('localhost:50051')
    stub = todo_pb2_grpc.TodoServiceStub(channel)

    response = stub.GetTodos(todo_pb2.Empty())

    return {
        "todos": [
            {"id": t.id, "title": t.title, "user_id": t.user_id, "user_name": t.user_name}
            for t in response.todos
        ]
    }


@app.get("/users")
def get_users():
    channel = grpc.insecure_channel('localhost:50052')
    stub = user_pb2_grpc.UserServiceStub(channel)

    response = stub.GetUsers(user_pb2.Empty())

    return {
        "users": [
            {"id": u.id, "name": u.name}
            for u in response.users
        ]
    }