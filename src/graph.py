from langgraph.graph import StateGraph, END

from src.state import ResearchState
from src.llm import get_llm
from src.tools import research_tool


llm = get_llm()


def tool_node(state: ResearchState):

    topic = state["topic"]

    tool_result = research_tool.invoke(topic)

    return {
        "topic": topic,
        "research": tool_result,
        "summary": ""
    }


def summary_node(state: ResearchState):

    prompt = f"""
You are an expert research assistant.

Research topic:
{state["topic"]}

Research information:
{state["research"]}

Create a clear and comprehensive research report.

Use exactly these sections:

1. Short Introduction
2. Important Points
3. Conclusion

Make the report informative, well structured,
and easy to understand.
"""

    response = llm.invoke(prompt)

    return {
        "summary": response.content
    }


builder = StateGraph(ResearchState)


builder.add_node("tool", tool_node)

builder.add_node("summary", summary_node)


builder.set_entry_point("tool")

builder.add_edge("tool", "summary")

builder.add_edge("summary", END)


graph = builder.compile()