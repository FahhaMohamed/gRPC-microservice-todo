# gRPC for Internal Communication (FastAPI + Python)

## 📌 Overview

This project demonstrates how **gRPC can be used for internal service-to-service communication** instead of REST in a microservice-style architecture.

The goal of this project is **learning and understanding**, not building a full production microservices system.

---

## 🎯 Objective

Most beginner examples use REST APIs for communication between services.

In this project, I explored:

👉 How gRPC works internally  
👉 Why gRPC is preferred over REST for internal services  
👉 How services communicate with each other using Protocol Buffers  

---

## 🏗️ Architecture

```
Client (Browser / Postman)
        ↓ REST
API Gateway (FastAPI)
        ↓ gRPC
   ┌───────────────┐
   │ Todo Service  │
   └──────┬────────┘
          ↓ gRPC
   ┌───────────────┐
   │ User Service  │
   └───────────────┘
```

---

## 🔄 Flow Explanation

### 1️⃣ External Request (REST)
- Client calls:
  ```
  GET /todos
  ```
- Request goes to **FastAPI API Gateway**

---

### 2️⃣ Internal Communication (gRPC)

- API Gateway → calls **Todo Service via gRPC**
- Todo Service → calls **User Service via gRPC**

---

### 3️⃣ Data Aggregation

- Todo Service fetches:
  - Todo data
  - User data (from User Service)
- Combines both results

---

### 4️⃣ Final Response

- Response goes back through:
  ```
  Todo Service → API Gateway → Client
  ```

---

## 📂 Project Structure

```
grpc-with-shell/
│
├── api_gateway/
│   └── main.py
│
├── proto/
│   ├── todo.proto
│   ├── user.proto
│   ├── *_pb2.py
│   └── *_pb2_grpc.py
│
├── todo_service/
│   └── server.py
│
├── user_service/
│   └── server.py
```

---

## ⚙️ Technologies Used

- FastAPI
- gRPC
- Protocol Buffers
- Python

---

## 🚀 How to Run

### 1️⃣ Install dependencies

```bash
pip install fastapi uvicorn grpcio grpcio-tools
```

---

### 2️⃣ Start User Service

```bash
python user_service/server.py
```

---

### 3️⃣ Start Todo Service

```bash
python todo_service/server.py
```

---

### 4️⃣ Start API Gateway

```bash
uvicorn api_gateway.main:app --reload
```

---

### 5️⃣ Test API

```bash
GET http://localhost:8000/todos
```

---

## 🧠 Key Learning

- gRPC is faster than REST for internal communication
- Uses binary serialization (Protocol Buffers)
- Supports strict contracts
- Efficient service-to-service communication

---

## ⚠️ Notes

- This is a learning-focused project
- Not production-ready
- Focus is on understanding gRPC

---

## 💡 Future Improvements

- Dockerize services
- Add authentication
- Add database
