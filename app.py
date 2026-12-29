from dotenv import load_dotenv
load_dotenv(override=True)

import sys
from deepagents import create_deep_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch

tavily_search = TavilySearch(max_results=3, search_depth="advanced")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_retries=2)

agent = create_deep_agent(
    model=model,
    tools=[tavily_search],
    system_prompt=(
        "Always search the web with tavily_search before answering. "
        "Do the searches yourself. Use only facts found in the results. "
        "Cite the full URL for every claim. If you cannot verify something, say so."
        " Do at most 3 searches and do not delegate to sub-agents."
    ),
)

question = sys.argv[1] if len(sys.argv) > 1 else (
    "Research GPUs available in the US in 2026 and write a short report with sources."
)

result = agent.invoke({"messages": [{"role": "user", "content": question}]})
for m in result["messages"]:
    for call in getattr(m, "tool_calls", []):
        print("TOOL USED:", call["name"], call["args"])
print(result["messages"][-1].text)