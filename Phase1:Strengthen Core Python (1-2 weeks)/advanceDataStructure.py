from collections import Counter



dict1 = {"name":"gurpreet","age":33,"gender":"male"}
# for i in dict1:
#     print(dict1[i])
# print(dict1.values())
# print(dict1.keys())

trades = [
    {
        "trade_id": "TRD1001",
        "instrument": "Government Bond",
        "symbol": "IND10Y",
        "trade_type": "Buy",
        "quantity": 1000,
        "price": 102.75,
        "trade_date": "2026-04-21",
        "status": "Executed"
    },
    {
        "trade_id": "TRD1002",
        "instrument": "Corporate Bond",
        "symbol": "TATA25",
        "trade_type": "Sell",
        "quantity": 500,
        "price": 98.40,
        "trade_date": "2026-04-21",
        "status": "Executed"
    },
    {
        "trade_id": "TRD1003",
        "instrument": "Treasury Bill",
        "symbol": "TBILL91",
        "trade_type": "Buy",
        "quantity": 2000,
        "price": 99.10,
        "trade_date": "2026-04-20",
        "status": "Pending"
    },
    {
        "trade_id": "TRD1004",
        "instrument": "Government Bond",
        "symbol": "IND5Y",
        "trade_type": "Buy",
        "quantity": 750,
        "price": 101.25,
        "trade_date": "2026-04-19",
        "status": "Executed"
    },
    {
        "trade_id": "TRD1004",
        "instrument": "Government Bond",
        "symbol": "IND5Y",
        "trade_type": "Buy",
        "quantity": 750,
        "price": 101.25,
        "trade_date": "2026-04-19",
        "status": "Executed"
    },
    {
        "trade_id": "TRD1005",
        "instrument": "Corporate Bond",
        "symbol": "RELIANCE30",
        "trade_type": "Sell",
        "quantity": 300,
        "price": 97.85,
        "trade_date": "2026-04-18",
        "status": "Cancelled"
    }
]

for trade in trades:
    if(trade["trade_type"]=="Sell"):
        print(trade["symbol"])
        print("\n")
print(len(trades))

quantity=0
quantityBuy=0
for trade in trades:
    quantity+=trade["quantity"]
    if(trade["trade_type"]=="Buy"):
        quantityBuy+=trade["quantity"]
        
print(f"Total quantity traded: {quantity}")
print(f"Total quantity traded for buy: {quantityBuy}")

avgPrice=0
for trade in trades:
    avgPrice+=trade["price"]
avgPrice/=len(trades)
print(f"Avg price {avgPrice}")

# sort trades by price
trades.sort(key=lambda i: i["price"])

for trade in trades:
    print(trade)
    print("\n")

print(f'Lowest price trade is {trades[0]["instrument"]}')
print(f'Highest price trade is {trades[len(trades)-1]["instrument"]}')

ExecutedTrades=list()
for trade in trades:
    if trade["status"]=="Executed":
        ExecutedTrades.append(trade)

for trade in ExecutedTrades:
    print(trade)
    print("\n")

# 16.
# def get_trades_by_date(trades, date):
#     return 

def portfolio_exposure(trades):
    total=1
    for trade in trades:
        if(trade["trade_type"]=="Buy"):
            total+=trade["quantity"]*trade["price"]
    return total


print(portfolio_exposure(trades))

for trade in trades:
    if(trade["trade_id"]=="TRD1001"):
        trade["status"]="Successful"

for trade in trades:
    print(trade)

# 20.
# tradeDict=dict()
# for trade in trades:
#         tradeDict.append(trade["trade_id"])

duplicates=list()
seen=list()
for trade in trades:
    if trade in duplicates:
        duplicates.append(trade)
    else:
        seen.append(trade)

print("\n\n dupllicate trades  ")

def trade_duplicate_logic()