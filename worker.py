import pika
import os
import time
import json
from dotenv import load_dotenv

load_dotenv()
RABBITMQ_URL = os.getenv("RABBITMQ_URL")

def process_transaction(ch, method, properties, body):
    """The function that runs when a message is received"""
    transaction = json.loads(body)
    print(f"\n⚙️  [WORKER] Received Transaction: {transaction['txn_id']}")
    print(f"   💸 Transferring ₹{transaction['amount']} from {transaction['sender']}")
    
    # Simulate heavy processing (AI Check + Database Save)
    print("   ⏳ Running AI checks and saving to Database...")
    time.sleep(2)  # 2 seconds of heavy lifting
    
    print(f"   ✅ [WORKER] Success: {transaction['txn_id']} Settled!")
    
    # Tell RabbitMQ the job is done, remove it from queue
    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_worker():
    """Connects to RabbitMQ and listens for messages continuously"""
    print("🛡️ Sentinel Worker Connecting to CloudAMQP...")
    params = pika.URLParameters(RABBITMQ_URL)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    
    # Ensure queue exists
    channel.queue_declare(queue='transaction_queue', durable=True)
    
    # Tell RabbitMQ to give worker 1 message at a time (Fair dispatch)
    channel.basic_qos(prefetch_count=1)
    
    # Start listening
    channel.basic_consume(queue='transaction_queue', on_message_callback=process_transaction)
    
    print("🎧 Worker is actively listening for transactions. To exit press CTRL+C")
    channel.start_consuming()

if __name__ == "__main__":
    start_worker()