# Chat with History using Google's Gemini AI

This is a simple chat application that uses Google's Gemini AI model to maintain a conversation with history.

## Prerequisites

1. Python 3.x
2. A Google AI Studio API key
3. Required Python packages (install using `pip install -r requirements.txt`):
   - google-genai

## Setup

1. **Get your API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key if you don't have one

2. **Set up your Environment Variable**
   
   Set the `GOOGLE_API_KEY` environment variable with your API key:

   Windows (PowerShell):
   ```powershell
   $env:GOOGLE_API_KEY = 'your-api-key'
   ```

   Windows (Command Prompt):
   ```cmd
   set GOOGLE_API_KEY=your-api-key
   ```

   Linux/macOS:
   ```bash
   export GOOGLE_API_KEY='your-api-key'
   ```

3. **Install Dependencies**
   ```bash
   pip install -q -U google-genai
   ```

## Running the Application

1. Clone or download this repository
2. Make sure your API key is set in your environment variables
3. Run the chat application:
   ```bash
   python chat_with_history.py
   ```

## Features

- Interactive chat interface
- Maintains conversation history
- Uses Google's Gemini AI model for responses

## Files

- `chat_with_history.py`: Main chat application with conversation history
- `gemini_test.py`: Simple test script for the Gemini API

## Note

Remember to never share your API key publicly or commit it to version control. Always use environment variables for sensitive information.