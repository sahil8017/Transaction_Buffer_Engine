import requests
import time

print("🚀 Initiating Chaos Test: 50 Transactions in 1 Second!")
print("-" * 50)

start_time = time.time()

# Firing 50 API requests instantly
for i in range(1, 51):
    # Constructing the API URL for each user
    url = f"http://127.0.0.1:8000/transfer?txn_id=CHAOS_{i}&sender=User_{i}&amount=1000"
    
    # Hitting the FastAPI Gateway
    response = requests.post(url)
    
    # Printing the instant Gateway response
    print(f"🔥 Fired Request {i}/50 -> Gateway says: {response.json()['status']}")

end_time = time.time()
print("-" * 50)
print(f"✅ All 50 requests accepted by Gateway in {round(end_time - start_time, 2)} seconds!")
print("👀 Ab apne Worker (Right Terminal) ko dekho, woh aaram se ek-ek karke process kar raha hoga!")