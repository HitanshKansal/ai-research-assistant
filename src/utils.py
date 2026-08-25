import os


def save_research(topic: str, summary: str):
    """
    Save the research summary inside the history folder.
    """

    # Create history folder if it does not exist
    os.makedirs("history", exist_ok=True)

    # Replace spaces with underscores for filename
    filename = topic.replace(" ", "_") + ".md"

    filepath = os.path.join("history", filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(f"# Research Topic: {topic}\n\n")
        file.write(summary)

    return filepath