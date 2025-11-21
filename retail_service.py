import requests, uuid, datetime

def confirm_delivery():
    for i in range(2):
        payload = {
            "service": "Retail",
            "action": f"Shipment received (Lot #{i+1}, 50 boxes)",
            "event_id": str(uuid.uuid4()),
            "timestamp": str(datetime.datetime.now())
        }
        res = requests.post("http://127.0.0.1:8000/add_event", json=payload)
        print(res.json())

if __name__ == "__main__":
    confirm_delivery()