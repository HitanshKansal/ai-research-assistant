import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "What is Artificial Intelligence? Answer in one short sentence."
)

print(response.content)