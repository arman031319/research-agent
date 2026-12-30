import statistics
import yfinance as yf


def stock_risk(ticker: str, investment: float) -> dict:
    """Calculate daily volatility and 95% one-day Value at Risk for a stock.

    ticker: Yahoo Finance symbol, for example RELIANCE.NS
    investment: amount invested in rupees
    """
    prices = yf.Ticker(ticker).history(period="1y")["Close"]
    returns = (prices.pct_change().dropna() * 100).tolist()
    if len(returns) < 100:
        return {"error": "Not enough price data for " + ticker}

    days = max(1, len(returns) * 5 // 100)
    cutoff = sorted(returns)[days - 1]

    return {
        "ticker": ticker,
        "days_of_data": len(returns),
        "daily_volatility_percent": round(statistics.stdev(returns), 2),
        "var_95_rupees": round(-cutoff / 100 * investment),
    }


if __name__ == "__main__":
    print(stock_risk("RELIANCE.NS", 50000))