from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import hashlib, datetime, uuid

app = FastAPI(title="Blockchain Service")

# Allow frontend or clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Blockchain Classes ---
class Block:
    def __init__(self, index, timestamp, data, previous_hash=''):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.create_hash()

    def create_hash(self):
        txt = f"{self.index}{self.previous_hash}{self.timestamp}{self.data}{self.nonce}".encode()
        return hashlib.sha256(txt).hexdigest()

    def mine_block(self, difficulty):
        target = '0' * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.create_hash()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 2  # plus rapide pour la démo

    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), "Genesis Block", "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, data):
        new_block = Block(len(self.chain), datetime.datetime.now(), data, self.get_last_block().hash)
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        return new_block

# Initialize blockchain
blockchain = Blockchain()

# --- API Models ---
class Event(BaseModel):
    service: str
    action: str
    event_id: str = None
    timestamp: str = None

# --- API Endpoints ---
@app.post("/add_event")
def add_event(event: Event):
    # Assign unique ID and timestamp if not provided
    event_id = event.event_id or str(uuid.uuid4())
    timestamp = event.timestamp or str(datetime.datetime.now())
    data = f"{event_id} | {event.service}: {event.action} | {timestamp}"
    block = blockchain.add_block(data)
    return {"message": "Event recorded", "hash": block.hash, "data": data}

@app.get("/chain")
def get_chain():
    return [
        {
            "index": b.index,
            "timestamp": str(b.timestamp),
            "data": b.data,
            "hash": b.hash,
            "previous_hash": b.previous_hash
        }
        for b in blockchain.chain
    ]

@app.get("/validate_chain")
def validate_chain():
    for i in range(1, len(blockchain.chain)):
        current = blockchain.chain[i]
        previous = blockchain.chain[i-1]
        if current.hash != current.create_hash() or current.previous_hash != previous.hash:
            return {"valid": False, "error_at_block": i}
    return {"valid": True}