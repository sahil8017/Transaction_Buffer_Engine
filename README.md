# ⚡ Transaction Buffer Engine: Asynchronous Processing Architecture

A high-performance, resilient API Gateway and Background Worker system built with **Python (FastAPI)** and **RabbitMQ (CloudAMQP)**.

This project demonstrates the core principles of an Event-Driven API Architecture. It ensures **Zero Data Loss** and **High Availability** by instantly offloading heavy transaction requests to a robust message broker. If a massive traffic spike hits the server, the system simply absorbs the shock by buffering the requests and processing them steadily in the background without crashing.

---

## 🎯 Main Motive & What It's All About
*(Read this to quickly understand the project's core purpose!)*

- **The Problem:** Traditional REST APIs process requests synchronously. When thousands of requests hit simultaneously (Traffic Spikes), the server tries to process all of them at once. This leads to database locks, high latency, timeouts, and ultimately, catastrophic server crashes.
- **The Solution:** This application introduces a **Transaction Buffer**—a Message Queue (RabbitMQ). Instead of processing transactions immediately, the Gateway instantly accepts the request, drops it into a secure, durable queue (the buffer), and immediately returns a "Success" response to the user.
- **The Processing:** A dedicated **Background Worker** continuously listens to the queue, pulling and processing transactions one by one (or in batches) at a controlled and stable pace. Even if 100,000 requests hit in one second, the API remains lightning-fast, the database remains stable, and absolutely no data is lost.

<br>

## 🏗 Architecture

The system is designed with a decoupled microservice architecture:

1. **The API Gateway (FastAPI):** Exposes a blazing-fast `/transfer` endpoint. It exists purely to accept incoming financial data, perform basic validation, and confidently fire it into the messaging queue.
2. **The Message Broker (RabbitMQ):** Acts as the "Buffer Engine". It holds thousands of pending transactions securely in the cloud (CloudAMQP) until background workers are available to process them.
3. **The Background Worker (Python + Pika):** The silent workhorse. It securely connects to RabbitMQ, picks up one job at a time, simulates heavy AI/DB processing, and safely acknowledges completion once the job is finished.
4. **The Chaos Tester (Python):** A stress-testing script meticulously designed to bombard the API Gateway with rapid, concurrent network requests to prove the system's unshakeable scalability and resilience.

<br>

## 🚀 Quick Start (Local Setup)

Follow these simple steps from your terminal to spin up the entire architecture on your local machine.

### 1. Clone the Repository
```bash
git clone https://github.com/sahil8017/Transaction_Buffer_Engine.git
cd Transaction_Buffer_Engine
# Note: Since the parent folder might be named Shock_Absorber_Project locally, ensure you are in the correct directory.
```

### 2. Create a Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
You'll need `fastapi` and `uvicorn` (for the API), `pika` (for RabbitMQ), and `python-dotenv`.
```bash
pip install -r requirements.txt
```

### 4. Configure Your Message Broker
The project requires a CloudAMQP (RabbitMQ) instance to act as the buffer. 
1. Create a `.env` file in the root directory.
2. Add your **RabbitMQ Connection URI**:
```env
RABBITMQ_URL=amqps://<username>:<password>@<your-cluster>.rmq.cloudamqp.com/<vhost>
```

### 5. Launch the System (Two Terminals Required)

**Terminal 1: Start the API Gateway**
```bash
uvicorn api_gateway:app --reload
```
*The API Gateway will be live and ready to accept requests at `http://127.0.0.1:8000`*

**Terminal 2: Start the Background Worker**
```bash
python worker.py
```
*The worker will securely connect to the queue and actively listen for incoming jobs.*

<br>

## 💻 Usage & Features

Once running, you can interact with the system and witness the powerful buffering architecture in real-time execution.

### 📝 1. Single Transaction
You can hit the gateway manually using Postman or cURL. The gateway will instantly accept it and route it to the background.
```bash
curl -X POST "http://127.0.0.1:8000/transfer?txn_id=TXN001&sender=Alice&amount=5000"
```
**Expected Outcome:** The Gateway responds immediately with a success message. A second later, the isolated Worker (in Terminal 2) logs the processing and permanent settlement of the transaction.

### 🌪️ 2. Simulate Extreme Traffic (Chaos Test)
Want to see the Transaction Buffer genuinely work under ultimate pressure? Run the chaos tester!
Open a **3rd Terminal** and execute:
```bash
python chaos_test.py
```
**Expected Outcome:** The test fiercely fires 50 instant requests. The API Gateway accepts **ALL 50** in less than a second without breaking a sweat. Meanwhile, your Worker continues to process them calmly and securely, one by one, ensuring your hypothetical database never crashes under panic-level load.

<br>

## 🛠 Tech Stack Details

- **Language:** Python 3.x
- **API Framework:** `fastapi` 0.104.1 (Asynchronous Web Framework)
- **ASGI Server:** `uvicorn` 0.24.0
- **Message Broker:** RabbitMQ via CloudAMQP
- **Messaging Protocol:** AMQP 0-9-1 using `pika` 1.3.2
- **Environment Management:** `python-dotenv` 1.0.0
- **Testing:** Standard Python `requests` library for chaos testing
