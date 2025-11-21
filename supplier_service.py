import requests, uuid, datetime

def send_shipments():
    for i in range(3):
        payload = {
            "service": "Supplier",
            "action": f"Shipment created ({10*(i+1)} boxes)",
            "event_id": str(uuid.uuid4()),
            "timestamp": str(datetime.datetime.now())
        }
        res = requests.post("http://127.0.0.1:8000/add_event", json=payload)
        print(res.json())

if __name__ == "__main__":
    send_shipments()