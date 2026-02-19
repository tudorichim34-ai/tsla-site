import os
import time
from flask import Flask, jsonify
import yfinance as yf

app = Flask(__name__)

def get_tsla_price():
    stock = yf.Ticker("TSLA")
    hist = stock.history(period="1d", interval="1m")
    return float(hist["Close"].iloc[-1])

@app.get("/")
def home():
    return """
    <!doctype html>
    <html>
      <head>
        <meta charset="utf-8" />
        <title>TSLA Live Price</title>
      </head>
      <body>
        <h1>Tesla (TSLA) Price</h1>
        <p>Price: <strong id="price">Loading...</strong></p>
        <p>Last update: <span id="time">...</span></p>

        <script>
          async function refreshPrice() {
            const res = await fetch("/api/price");
            const data = await res.json();
            document.getElementById("price").textContent = "$" + data.price.toFixed(2);
            document.getElementById("time").textContent = data.time;
          }

          refreshPrice();
          setInterval(refreshPrice, 10000); // every 10 seconds
        </script>
      </body>
    </html>
    """

@app.get("/api/price")
def api_price():
    price = get_tsla_price()
    return jsonify(price=price, time=time.strftime("%Y-%m-%d %H:%M:%S"))

if __name__ == "__main__":
    # IMPORTANT for hosting: listen on 0.0.0.0 and use PORT environment variable
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)

