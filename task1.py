import yfinance as yf
import pandas as pd


class TradingStrategy:
    def __init__(self, symbol, start_date, end_date, budget=5000):
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.budget = budget
        self.data = None
        self.position = 0
        self.balance = budget
        self.buy_price = 0

    def download_and_clean_data(self):
        df = yf.download(self.symbol, start=self.start_date, end=self.end_date)

        #print(df)
        #print("\n\n")

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        self.data = df.drop_duplicates().ffill()
        print(f"Data downloaded for {self.symbol}")
        print(self.data)

    def calculate_indicators(self):
        self.data['MA50'] = self.data['Close'].rolling(window=50).mean()
        self.data['MA200'] = self.data['Close'].rolling(window=200).mean()

    def run_strategy(self):
        for index, row in self.data.iterrows():
            price = float(row['Close'])
            ma50 = row['MA50']
            ma200 = row['MA200']

            if pd.isna(ma50) or pd.isna(ma200):
                continue

            # Golden Cross (Buy Signal)
            if ma50 > ma200 and self.position == 0:
                self.position = self.budget // price
                self.buy_price = price
                self.balance -= (self.position * price)
                print(f"[{index.date()}] BUY: {self.position} shares at ${price:.2f}")

            # Death Cross (Sell Signal)
            elif ma50 < ma200 and self.position > 0:
                self.balance += (self.position * price)
                profit = (price - self.buy_price) * self.position
                print(f"[{index.date()}] SELL at ${price:.2f} | Profit/Loss: ${profit:.2f}")
                self.position = 0

        if self.position > 0:
            last_price = float(self.data['Close'].iloc[-1])
            self.balance += (self.position * last_price)
            print(f"--- Force closed at last day (${last_price:.2f}) ---")
            self.position = 0

    def evaluate(self):
        total_profit = self.balance - self.budget
        print(f"\n" + "="*20)
        print(f"Final Balance: ${self.balance:.2f}")
        print(f"Total Net Profit: ${total_profit:.2f}")
        print("="*20)



alex_bot = TradingStrategy("AAPL", "2018-01-01", "2023-12-31")
alex_bot.download_and_clean_data()
alex_bot.calculate_indicators()
alex_bot.run_strategy()
alex_bot.evaluate()

