# Restaurant Review Bot

This project is a simple chatbot that answers questions about a pizza restaurant using real customer reviews. It uses language models and vector search to find relevant reviews and generate expert answers.

## Features

- Loads and embeds restaurant reviews from a CSV file (`realistic_restaurant_reviews.csv`)
- Stores review embeddings in a local vector database (`vector.py`)
- Retrieves relevant reviews for user questions
- Uses a language model to answer questions based on reviews (`main.py`)
- Interactive command-line interface

## Files

- `vector.py`: Loads reviews, creates embeddings, and sets up the vector store for retrieval.
- `main.py`: Runs the chatbot, retrieves relevant reviews, and generates answers using a language model.

## Requirements

- Python 3.8+
- `langchain_ollama`
- `langchain_chroma`
- `langchain_core`
- `pandas`
- Local LLM model: `llama3.2` (for answering questions)
- Local embedding model: `mxbai-embed-large` (for review embeddings)

> **Note:** Both models (`llama3.2` and `mxbai-embed-large`) must be available on your local machine for the bot to function.

## Usage

1. Place your reviews in `realistic_restaurant_reviews.csv`.
2. Install dependencies:
   ```
   pip install langchain_ollama langchain_chroma langchain_core pandas
   ```
3. Run the bot:
   ```
   python main.py
   ```
4. Enter your questions about the pizza restaurant.

## Notes

- The first run will create a local vector database from your reviews.
- The bot uses the `llama3.2` model for answering questions.
