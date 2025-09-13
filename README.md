# USSD Simulator

A simple command-line tool to simulate USSD sessions.

## Features

- Start a new USSD session.
- Interact with a USSD application.
- Restart a session.

## Requirements

- Python 3
- The packages listed in `requirements.txt`

## Installation

1. Clone the repository.
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. Create a `.env` file by copying the `.env.example` file:
   ```bash
   cp .env.example .env
   ```
2. Edit the `.env` file with your USSD application details (URL, phone number, service code).

## Usage

Run the simulator:
```bash
python main.py
```

## How it works

The `main.py` script runs a command-line USSD simulator.

- It loads environment variables from a `.env` file.
- It starts a new USSD session with a unique session ID.
- It makes POST requests to the configured USSD application URL.
- It handles `CON` (continue) and `END` (end) responses from the USSD application.
- You can restart a session or quit the simulator after a session ends.
