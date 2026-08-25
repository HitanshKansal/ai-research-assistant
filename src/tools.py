from langchain_core.tools import tool
from src.llm import get_llm

llm = get_llm()

@tool
def research_tool(topic: str) -> str:
    """
    Generate detailed research content for a given topic.
    """

    prompt = f"""
    Research the topic: {topic}

    Write a detailed research report in Markdown format.

    Include only these sections:

    # Research Report

    ## 1. Short Introduction
    Give a clear introduction in 150-200 words.

    ## 2. Important Points
    Explain the main concepts using bullet points.

    ## 3. Conclusion
    Give a short conclusion in 100 words.
    """

    response = llm.invoke(prompt)
    return response.content