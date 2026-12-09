import ccxt
import time
import requests
import pandas as pd

# --- CONFIG ---
TELEGRAM_BOT_TOKEN = "9244619438:AAFlYaR2AErmZw-hwXcTd2UtDvEv72j8XfE"
TELEGRAM_CHAT_ID = "1499069680"
SYMBOL = "BTC/USDT"  # Aap yahan market change kar sakte hain
TIMEFRAME = '1H'

# Exchange Setup (BingX example)
exchange = ccxt.bingx()

def fetch_data():
    ohlcv = exchange.fetch_ohlcv(SYMBOL, TIMEFRAME, limit=30)
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    return df

def calculate_prn(price):
    if price >= 10000: step = 1000.0
    elif price >= 1000: step = 100.0
    elif price >= 100: step = 10.0
    elif price >= 10: step = 1.0
    elif price >= 1: step = 0.1
    else: step = 0.05
    floor = (price // step) * step
    ceil = floor + step
    return floor, ceil, step

def run_engine():
    print(f"Habibi Master Engine Started for {SYMBOL}...")
    while True:
        try:
            df = fetch_data()
            last = df.iloc[-1]
            prev = df.iloc[-2] # Confirmed candle check karne ke liye
            
            # Math Engine
            c_range = max(last['high'] - last['low'], 0.0001)
            body = abs(last['close'] - last['open'])
            body_pct = (body / c_range) * 100
            upper_wick_pct = ((last['high'] - max(last['open'], last['close'])) / c_range) * 100
            lower_wick_pct = ((min(last['open'], last['close']) - last['low']) / c_range) * 100
            
            # Vol Logic
            rvol = last['volume'] / df['volume'].rolling(20).mean().iloc[-1]
            
            # PRN Logic
            floor, ceil, step = calculate_prn(last['close'])
            
            # Signal Logic (Habibi Rules)
            is_hammer = (body_pct >= 15) and (lower_wick_pct >= 50) and (last['low'] <= floor)
            is_star = (body_pct >= 15) and (upper_wick_pct >= 50) and (last['high'] >= ceil)
            
            if is_hammer:
                msg = f"🎯 HABIBI HAMMER REJECTION on {SYMBOL}\nPrice: {last['close']}\nFarsh: {floor}"
                requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json={"chat_id": TELEGRAM_CHAT_ID, "text": msg})
            
            if is_star:
                msg = f"📉 HABIBI STAR REJECTION on {SYMBOL}\nPrice: {last['close']}\nDeewar: {ceil}"
                requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json={"chat_id": TELEGRAM_CHAT_ID, "text": msg})
            
            time.sleep(60) # Har minute check karega
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(5)

if __name__ == '__main__':
    run_engine()
import threading
from flask import Flask
import os
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "Habibi Trading Bot is Online!"

# Aapka trading logic yahan shuru hoga
def run_trading_bot():
    while True:
        print("Bot is scanning market...")
        # Yahan apna trading logic chalayein
        time.sleep(60) 

if __name__ == '__main__':
    # Bot ko background mein shuru karein
    threading.Thread(target=run_trading_bot).start()
    
    # Render ke liye zaroori port binding
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
