# Supply Chain Blockchain Demo

A lightweight educational project that demonstrates how supply-chain events can be recorded in a blockchain-like ledger. Supplier, transport, and retail services send events to a FastAPI blockchain service, where each event is mined into a block and exposed through a REST API.

A responsive browser interface provides live block visualization, service filtering, chain validation, and quick actions for recording supply-chain events.

## Features

- In-memory blockchain implementation with a genesis block
- SHA-256 block hashing and proof-of-work mining
- Configurable mining difficulty (two leading zeroes by default)
- Supplier, transport, and retail event producers
- REST endpoints to add events, inspect the chain, and validate integrity
- Interactive React interface loaded directly in the browser
- CORS support for local browser and API clients
- Automatic Swagger/OpenAPI documentation

## Architecture

```text
+------------------+       +--------------------+
| Supplier service |       |                    |
+--------+---------+       |                    |
         |                 |                    |
         v                 |                    |
+------------------+       |                    |
| Transport service|------>| Blockchain API     |
+--------+---------+       | FastAPI            |
         |                 |                    |
         v                 | - Add events       |
+------------------+       | - Mine blocks      |
| Retail service   |------>| - Validate chain   |
+------------------+       |                    |
                           +---------+----------+
                                     ^
                                     | HTTP/JSON
                           +---------+----------+
                           | React browser UI   |
                           | frontend/          |
                           | blockchain-demo.html
                           +--------------------+
```

The project is an intentionally small local demo rather than a distributed blockchain. The blockchain is stored in process memory and is reset whenever `blockchain_service.py` restarts.

## Project Structure

```text
.
├── blockchain_service.py    # FastAPI blockchain API
├── supplier_service.py      # Sends supplier shipment events
├── transport_service.py      # Sends transport events
├── retail_service.py         # Sends retail delivery events
└── frontend/
    └── blockchain-demo.html # React-based dashboard
```

## Requirements

- Python 3.10 or newer
- A modern web browser
- Internet access for the frontend's React, ReactDOM, Babel, and Google Fonts CDN resources

Python packages:

```text
fastapi
uvicorn
requests
```

## Installation

Clone the repository and install the Python dependencies:

```bash
git clone https://github.com/hatimSa/Blockhain-and-Microservices.git
cd Blockhain-and-Microservices

python -m venv .venv
source .venv/bin/activate

pip install fastapi uvicorn requests
```

On Windows, activate the virtual environment with:

```powershell
.venv\Scripts\activate
```

## Running the Demo

### 1. Start the blockchain API

```bash
uvicorn blockchain_service:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

### 2. Start the browser dashboard

In a second terminal, serve the static frontend:

```bash
python -m http.server 8080 --directory frontend
```

Open `http://127.0.0.1:8080/blockchain-demo.html`.

### 3. Generate supply-chain events

With the API running, open additional terminals and run each producer script:

```bash
python supplier_service.py
python transport_service.py
python retail_service.py
```

The scripts send fixed demo events to `http://127.0.0.1:8000/add_event`. Refresh the dashboard or use the **Refresh Chain** button to view newly mined blocks.

## API Reference

### `POST /add_event`

Creates, mines, and appends a block containing a supply-chain event.

Example request:

```bash
curl -X POST http://127.0.0.1:8000/add_event \
  -H "Content-Type: application/json" \
  -d '{
    "service": "Supplier",
    "action": "Shipment created (50 boxes)"
  }'
```

Example response:

```json
{
  "message": "Event recorded",
  "hash": "<64-character SHA-256 block hash>",
  "data": "<event identifier> | Supplier: Shipment created (50 boxes) | <timestamp>"
}
```

The request fields are:

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `service` | string | Yes | Event origin, such as Supplier, Transport, or Retail |
| `action` | string | Yes | Description of the supply-chain action |
| `event_id` | string | No | Unique event identifier; generated as a UUID when omitted |
| `timestamp` | string | No | Event timestamp; generated when omitted |

### `GET /chain`

Returns the complete in-memory chain, including the genesis block.

```bash
curl http://127.0.0.1:8000/chain
```

### `GET /validate_chain`

Checks block hashes and links between consecutive blocks.

```bash
curl http://127.0.0.1:8000/validate_chain
```

Response for a valid chain:

```json
{
  "valid": true
}
```

For an invalid chain, the response identifies the first affected block:

```json
{
  "valid": false,
  "error_at_block": 2
}
```

## How a Block Is Created

1. A service submits a JSON event.
2. The API assigns a UUID and timestamp if they are missing.
3. The event is formatted as a block data string.
4. A block is created with the previous block's hash.
5. Proof-of-work mining increments a nonce until the block hash starts with two zeroes.
6. The mined block is appended to the chain.

Validation checks that every block's hash is internally valid and that each block references the previous block's hash.

## Blockchain Dashboard

The dashboard supports:

- Selecting the supplier, transport, or retail service
- Recording custom events
- Viewing blocks with the latest block first
- Filtering blocks by service
- Refreshing chain data
- Checking chain validity
- Running predefined quick actions
- Viewing block timestamps, indexes, hashes, and previous hashes

## Limitations

This project is designed for local learning and demonstration:

- Data is lost when the API process stops.
- There is no database or persistent storage.
- There is no authentication or authorization.
- There is no peer-to-peer networking or distributed consensus.
- Events are not signed or cryptographically authenticated.
- Proof-of-work uses a fixed difficulty of two and does not protect a public network.
- Chain files and API state are not replicated across nodes.

Do not use this implementation as a production supply-chain or blockchain system.

## Development Notes

The dashboard calls `127.0.0.1:8000`, so keep the API on the default local address and port. To use another host or port, update `API_BASE` in `frontend/blockchain-demo.html` and the producer URLs in `supplier_service.py`, `transport_service.py`, and `retail_service.py`.

To check Python syntax:

```bash
python -m py_compile blockchain_service.py supplier_service.py transport_service.py retail_service.py
```

## License

No license file is currently included. All rights are retained by the repository owner unless a license is added.
