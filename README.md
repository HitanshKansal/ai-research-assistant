# AI Research Assistant

AI Research Assistant is a simple Streamlit app that helps create clear research summaries from any topic you enter.

It uses Gemini for generating the content and LangGraph for organizing the research flow. The final output is shown as a clean Markdown report with an introduction, important points, and a conclusion.

## Features

- Enter any research topic
- Generate a structured report
- View the result directly in the browser
- Clear the current result and start again
- Built with Streamlit, LangChain, LangGraph, and Gemini

## Project Structure

```text
ai_research_assistant/
  app.py
  requirements.txt
  src/
    graph.py
    llm.py
    tools.py
    state.py
    utils.py
    pdf_generator.py
  tests/
```

## Requirements

- Python 3.10 or higher
- A Google Gemini API key

## Setup

Clone the project and move into the folder:

```bash
git clone https://github.com/HitanshKansal/ai-research-assistant.git
cd ai-research-assistant
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

## Run the App

```bash
streamlit run app.py
```

Open the local Streamlit URL in your browser, enter a topic, and click **Research**.

## How It Works

The app takes the topic from the user and passes it into a LangGraph workflow.

The workflow has two main steps:

1. Generate research content for the topic.
2. Convert that content into a simple structured report.

The report is then displayed in the Streamlit interface.

## Notes

This project is meant to be easy to understand and extend. You can add features like PDF download, saved history, source links, or web search support later.
