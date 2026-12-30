import yfinance as yf

prices = yf.Ticker("RELIANCE.NS").history(period="2y")["Close"]
returns = (prices.pct_change().dropna() * 100).tolist()

window = 250
breaches = 0

for i in range(window, len(returns)):
    past = returns[i - window:i]             # only the 250 days before day i
    days = len(past) * 5 // 100              # 12
    cutoff = sorted(past)[days - 1]          # VaR, as a % return
    if returns[i] < cutoff:                  # actual day was worse
        breaches += 1

tested = len(returns) - window
print("Days tested:", tested)
print("Breaches:", breaches)
print("Breach rate %:", round(breaches / tested * 100, 1))

import statistics
print("Older volatility:", round(statistics.stdev(returns[:window]), 2))
print("Newer volatility:", round(statistics.stdev(returns[window:]), 2))