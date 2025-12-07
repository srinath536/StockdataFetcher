import yfinance as yf 
import datetime
ticker = yf.Ticker("AAPL")
start_date=datetime.datetime(2020, 1, 1)
end_date=datetime.datetime(2025, 12, 7)
data = ticker.history(start=start_date, end=end_date)



def daily_percentage_change(data):
    data['daily_pct_change'] = data['Close'].pct_change() * 100
    return data


def loss_profit_calculation(data):
    data['if bought 100 shares at opening price'] = data['Open'] * 100
    data['if sold 100 shares at closing price']= data['Close'] * 100
    data['profit/loss per 100 shares'] = data['if sold 100 shares at closing price'] - data['if bought 100 shares at opening price']
    return data 
data=daily_percentage_change(data)
data=loss_profit_calculation(data)
data.to_csv("AAPL_stock_data.csv")

def convert_csv_to_excel(csv_file,excel_file):
    import pandas as pd
    df=pd.read_csv(csv_file)
    df.to_excel(excel_file,index=False)

def ask():
    print("Do you want to convert the CSV file to Excel format? (yes/no)")
    choice=input().lower()
    if choice=='yes':
        convert_csv_to_excel("AAPL_stock_data.csv","AAPL_stock_data.xlsx")
        print("Conversion completed. File saved as AAPL_stock_data.xlsx")
    else:
        print("Conversion skipped.")
        print("You can find the CSV file named AAPL_stock_data.csv")


ask()
