\# Stock Risk Research Agent



Calculates daily volatility and historical 95% one-day VaR for a stock

in Python, then adds recent news with sources.

Adapted from Nebius's deep research cookbook, using Gemini.



\## Setup

1\. pip install -r requirements.txt

2\. Create a .env file with GOOGLE\_API\_KEY and TAVILY\_API\_KEY

3\. python app.py "Assess the risk of TCS.NS for a 50000 rupee investment"



\## Limitations

\- VaR is an estimate from one year of past data, not a maximum loss.

\- News summaries can be wrong or outdated. Check the sources.

\- Backtest on RELIANCE.NS (30 Dec 2026): 21 breaches in 245 days (8.6% vs 5% expected).



For learning only, not investment advice.

