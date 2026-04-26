import grpc
from concurrent import futures

from proto import user_pb2
from proto import user_pb2_grpc


class UserService(user_pb2_grpc.UserServiceServicer):

    def GetUsers(self, request, context):
        users = [
            user_pb2.User(id=1, name="John"),
            user_pb2.User(id=2, name="Alice"),
        ]
        return user_pb2.UserList(users=users)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:50052')
    server.start()
    print("User gRPC Service running on port 50052")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()