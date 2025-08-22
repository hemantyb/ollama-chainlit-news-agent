# Ollama Chainlit News Agent

This project uses Ollama and Chainlit to create a simple news agent. You provide a topic, and the agent fetches recent news articles using DuckDuckGo Search, then uses an Ollama model to edit and format them for publishing.

## Features

- Fetches real-time news articles based on a user-provided topic.
- Uses a local LLM (via Ollama) to process and reformat the news.
- Interactive chat interface powered by Chainlit.

## Prerequisites

- Python 3.7+
- [Ollama](https://ollama.com/) installed and running on your system.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/hemantyb/ollama-chainlit-news-agent
    cd ollama-chainlit-news
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Start the Ollama service:**
    Make sure your local Ollama server is running.
    ```bash
    ollama serve
    ```

2.  **Pull the required model:**
    This project uses the `qwen3:1.7b` model. Pull it from the Ollama library:
    ```bash
    ollama pull qwen3:1.7b
    ```

3.  **Run the Chainlit application:**
    ```bash
    chainlit run ui.py -w
    ```
    The `-w` flag enables auto-reloading, so the app will restart automatically when you save changes to the code.

4.  **Open your browser:**
    Navigate to `http://localhost:8000` to interact with the news agent.

## File Structure

- `main.py`: Contains the core logic for fetching news (`get_news_articles`) and processing it with Ollama (`run_news_workflow`).
- `ui.py`: Defines the user interface and handles user interactions using Chainlit.
- `requirements.txt`: Lists the Python dependencies for the project.
- `.gitignore`: Specifies files and directories to be ignored by Git.
- `README.md`: This file.
