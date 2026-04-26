import grpc
from concurrent import futures

from proto import todo_pb2
from proto import todo_pb2_grpc

from proto import user_pb2
from proto import user_pb2_grpc


class TodoService(todo_pb2_grpc.TodoServiceServicer):

    def GetTodos(self, request, context):
        channel = grpc.insecure_channel('localhost:50052')
        user_stub = user_pb2_grpc.UserServiceStub(channel)

        user_response = user_stub.GetUsers(user_pb2.Empty())

        users_map = {u.id: u.name for u in user_response.users}

        todos = [
            {"id": 1, "title": "Learn gRPC", "user_id": 1},
            {"id": 2, "title": "Build Microservices", "user_id": 2},
        ]

        result = []
        for t in todos:
            result.append(
                todo_pb2.Todo(
                    id=t["id"],
                    title=t["title"],
                    user_id=t["user_id"],
                    user_name=users_map.get(t["user_id"], "Unknown")
                )
            )

        return todo_pb2.TodoList(todos=result)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    todo_pb2_grpc.add_TodoServiceServicer_to_server(TodoService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Todo Service running on 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()