from flask import Flask, render_template, request
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        stock = request.form["stock"]
        data = yf.download(stock, start="2022-01-01", end="2023-01-01")

        if data.empty:
            return render_template("index.html", error="Invalid stock symbol")

        # Calculate Moving Average
        data["MA20"] = data["Close"].rolling(window=20).mean()

        # Plot chart
        plt.figure(figsize=(10,5))
        plt.plot(data["Close"], label="Close Price")
        plt.plot(data["MA20"], label="20-Day MA")
        plt.legend()
        plt.title(f"{stock} Stock Price")
        
        if not os.path.exists("static"):
            os.makedirs("static")
            
        plt.savefig("static/chart.png")
        plt.close()

        return render_template("index.html", 
                               tables=[data.tail().to_html(classes='data')],
                               chart="chart.png")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)