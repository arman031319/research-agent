from datetime import date
from dotenv import load_dotenv
load_dotenv(override=True)

import sys
from deepagents import create_deep_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from risk import stock_risk

tavily_search = TavilySearch(max_results=3, topic="news", time_range="month")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_retries=2)

agent = create_deep_agent(
    model=model,
    tools=[stock_risk, tavily_search],
    system_prompt=(
        "You are a stock risk research assistant. "
        "Get all risk numbers from stock_risk and never calculate or guess them. "
        "Use tavily_search for recent company news and cite the full URL. "
        "Explain VaR in simple words. Do at most 3 searches and do not delegate."
        f" Today is {date.today()}. Only report news from the last month "
        "and give each item's date. If there is none, say so."
        " VaR here is historical: it is taken from the worst 5% of past daily returns, "
        "not calculated from volatility. It is an estimate, not a maximum loss or a guarantee."
    ),
)

question = sys.argv[1] if len(sys.argv) > 1 else (
    "Assess the risk of RELIANCE.NS for a 50000 rupee investment and add recent news."
)

result = agent.invoke({"messages": [{"role": "user", "content": question}]})

for m in result["messages"]:
    for call in getattr(m, "tool_calls", []):
        print("TOOL USED:", call["name"], call["args"])
    if m.type == "tool" and m.name == "stock_risk":
        print("TOOL RESULT:", m.content)

print(result["messages"][-1].text)