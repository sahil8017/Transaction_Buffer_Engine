from fastapi import FastAPI, BackgroundTasks
import pika
import os
import json
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()
RABBITMQ_URL = os.getenv("RABBITMQ_URL")

app = FastAPI(title="SentinelClear API Gateway")

def send_to_queue(transaction_data):
    """Pushes the transaction into the Cloud RabbitMQ Queue"""
    try:
        # Connect to CloudAMQP
        params = pika.URLParameters(RABBITMQ_URL)
        connection = pika.BlockingConnection(params)
        channel = connection.channel()
        
        # Ensure queue exists
        channel.queue_declare(queue='transaction_queue', durable=True)
        
        # Send message
        message = json.dumps(transaction_data)
        channel.basic_publish(
            exchange='',
            routing_key='transaction_queue',
            body=message,
            properties=pika.BasicProperties(
                delivery_mode=2,  # Make message persistent (won't lose if server restarts)
            )
        )
        print(f"📥 [GATEWAY] Sent to Queue: {transaction_data['txn_id']}")
        connection.close()
    except Exception as e:
        print(f"🚨 Queue Error: {e}")

@app.post("/transfer")
async def process_transfer(txn_id: str, sender: str, amount: float):
    """The endpoint that receives the hit"""
    transaction_data = {
        "txn_id": txn_id,
        "sender": sender,
        "amount": amount
    }
    
    # Send to background queue instead of processing directly
    send_to_queue(transaction_data)
    
    # Return INSTANT response to user (Zero lag)
    return {
        "status": "Accepted", 
        "message": "Transaction is in queue. Processing in background.",
        "txn_id": txn_id
    }

# Run command instruction for developer
if __name__ == "__main__":
    print("🚀 API Gateway Starting... Run this using: uvicorn api_gateway:app --reload")