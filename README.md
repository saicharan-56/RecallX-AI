
# RecallX AI

### Never forget a customer. Never repeat a failed solution.

RecallX AI is an intelligent customer support agent powered by Groq AI and Hindsight persistent memory.

It remembers previous customer conversations, recalls reported problems and helps support agents avoid repeating unsuccessful troubleshooting steps.

## Features

- Persistent customer memory using Hindsight AI.
- AI-powered customer support using Groq.
- Recalls previous customer complaints.
- Remembers customer-reported troubleshooting attempts.
- Provides personalized support based on conversation history.
- Python-based interactive chat interface.

## Technology Stack

- Python
- Groq AI
- Hindsight Memory
- Hindsight Python SDK

## Project Structure

```text
RecallX-AI/
├── main.py
├── .env
├── .gitignore
└── README.md
```

## Setup Instructions

1. Clone this repository.
2. Create a Python virtual environment.
3. Install the required packages:

```bash
pip install hindsight-client groq python-dotenv
```

4. Create a `.env` file and add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BASE_URL=https://api.hindsight.ai
```

5. Run the application:

```bash
python main.py
```

## How It Works

1. A customer starts a support conversation.
2. RecallX AI retrieves relevant previous customer memories.
3. Groq AI generates a response using the available context.
4. Customer-reported information is stored in Hindsight.
5. When the customer returns, RecallX AI can recall previous interactions.

## Project Goal

To make customer support more personalized, consistent and intelligent through persistent AI memory.

## Developed For

Hack With Hyderabad 4.0
