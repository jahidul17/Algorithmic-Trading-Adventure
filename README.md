## 📈 Algorithmic Trading Strategy with Python

This project simulates an algorithmic trading strategy built in Python using a class-based design for flexibility and clarity. Starting with a virtual budget of **$5000**, the strategy analyzes historical stock market data to make informed buy and sell decisions based on technical indicators.

Historical price data is fetched using the **yfinance** library. The data is then cleaned by removing duplicate entries and handling missing values. The strategy calculates **50-day** and **200-day moving averages** to identify market trends.

A **Golden Cross**—when the 50-day moving average crosses above the 200-day moving average—is used as a bullish signal to enter a trade. The system purchases the maximum number of shares allowed within the budget and exits the position when the signal reverses. If a position remains open at the end of the dataset, it is forcefully closed.

Finally, the project evaluates the trading performance by calculating overall **profit or loss**, providing insights into the effectiveness of the strategy. This project demonstrates skills in Python, object-oriented programming, data analysis, and basic algorithmic trading concepts.


## Setup Instructions

1. **Clone the repository**
    ```bash
    [git clone https://github.com/jahidul17/Halal_Mart](https://github.com/jahidul17/Algorithmic-Trading-Adventure.git)
    cd Algorithmic-Trading-Adventure
    ```

2. **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **Run the Project**
  ```bash
  python task1.py
 ```
