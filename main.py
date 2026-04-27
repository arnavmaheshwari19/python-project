import yfinance as yf
import pandas as pd
import ta
import matplotlib.pyplot as plt


def get_data(symbol):
    data = yf.download(symbol, period="6mo", interval="1d")
    return data


def add_indicators(data):

    data['EMA_20'] = ta.trend.ema_indicator(data['Close'], window=20)
    data['EMA_50'] = ta.trend.ema_indicator(data['Close'], window=50)

    data['RSI'] = ta.momentum.rsi(data['Close'], window=14)

    data['MACD'] = ta.trend.macd(data['Close'])
    data['MACD_signal'] = ta.trend.macd_signal(data['Close'])

    data['BB_high'] = ta.volatility.bollinger_hband(data['Close'])
    data['BB_low'] = ta.volatility.bollinger_lband(data['Close'])

    return data



def generate_signal(row):

    score = 0

    if row['EMA_20'] > row['EMA_50']:
        score += 1
    else:
        score -= 1

    
    if row['RSI'] < 30:
        score += 2
    elif row['RSI'] > 70:
        score -= 2

    
    if row['MACD'] > row['MACD_signal']:
        score += 1
    else:
        score -= 1

    if row['Close'] < row['BB_low']:
        score += 1
    elif row['Close'] > row['BB_high']:
        score -= 1

    if score >= 3:
        return "STRONG BUY 🚀"
    elif score == 2:
        return "BUY 🟢"
    elif score == 1:
        return "WEAK BUY 🟡"
    elif score == 0:
        return "HOLD ⚪"
    elif score == -1:
        return "WEAK SELL 🟠"
    elif score == -2:
        return "SELL 🔴"
    else:
        return "STRONG SELL 💥"



def apply_signals(data):
    data['Signal'] = data.apply(generate_signal, axis=1)
    return data



def plot_chart(data, symbol):
    plt.figure(figsize=(12,6))
    plt.plot(data['Close'], label='Price')
    plt.plot(data['EMA_20'], label='EMA 20')
    plt.plot(data['EMA_50'], label='EMA 50')

    plt.fill_between(data.index, data['BB_low'], data['BB_high'], alpha=0.1)

    plt.title(f"{symbol} Price Chart with Indicators")
    plt.legend()
    plt.show()



def main():
    symbol = input("Enter stock/crypto (e.g., AAPL or BTC-USD): ")

    data = get_data(symbol)
    data = add_indicators(data)
    data = apply_signals(data)

    print("\n== LAST 10 RECORDS ==")
    print(data[['Close','EMA_20','EMA_50','RSI','MACD','Signal']].tail(10))

    print("\n== LATEST SIGNAL ==")
    print(data['Signal'].iloc[-1])

    plot_chart(data, symbol)



if __name__ == "__main__":
    main()