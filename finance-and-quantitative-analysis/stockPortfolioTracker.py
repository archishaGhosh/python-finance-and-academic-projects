num_stocks_owned = int(input("How many stock do you own? "))

if num_stocks_owned <= 0:
    print("Invalid input. Nnumber of stock cannot be negative or 0")
    exit()

stockInformation = {}

for i in range(num_stocks_owned):
    stock = input(f"Stock {i+1}: ").upper()
    shares = int(input("Shares: "))
    purchasePrice = int(input("Purchase price: "))
    currentPrice = int(input("Current price: "))
    stockInformation[stock] = {
        "shares": shares,
        "purchasePrice": purchasePrice,
        "currentPrice": currentPrice
    }
    print()

#check if any stock has negative shares, current price or purchase price
for stock in stockInformation:
    if stockInformation[stock]["shares"] <= 0:
        print("Invalid input. Number of shares must be positive")
        exit()
    if stockInformation[stock]["currentPrice"] < 0:
        print("Invalid input. Current price must be positive")
        exit()
    if stockInformation[stock]["purchasePrice"] <= 0:
        print("Invalid input. Purchase price must be positive")
        exit()

def total_invested(stockInfo):
    total = 0
    for stock in stockInfo:
        total += (stockInfo[stock]["shares"] * stockInfo[stock]["purchasePrice"])
    return total

totalInvested = total_invested(stockInformation)
print("\n----PORTFOLIO SUMMARY----\n")

print(f"Total Invested: ${totalInvested:.2f}")

def current_portfolio_value(stockInfo):
    currentVal = 0
    for stock in stockInfo:
        currentVal += (stockInfo[stock]["shares"] * stockInfo[stock]["currentPrice"])
    return currentVal

currentPortfValue = current_portfolio_value(stockInformation)
print(f"Current Value: ${currentPortfValue:.2f}")

def total_profit(currentV, purchaseV):
    return currentV - purchaseV

totalProfitLoss = total_profit(currentPortfValue, totalInvested)
print(f"Total Profit: ${totalProfitLoss:.2f}")

def portfolio_return(currentV, purchaseV):
    if purchaseV == 0:
        return None
    
    percentage = ((currentV - purchaseV) / purchaseV) * 100
    return percentage

portfolioReturn = portfolio_return(currentPortfValue, totalInvested)
if portfolioReturn is None:
    print("Portfolio return cannot be calculated because totalInvested is 0")
else:
    print(f"Portfolio Return: {portfolioReturn:.2f}%")

def best_performing_stock(stockInfo):
    bestStock = None
    bestReturn = None
    for stock in stockInfo:
        purchasePrice = stockInfo[stock]["purchasePrice"]
        currentPrice = stockInfo[stock]["currentPrice"]
        stockReturn = portfolio_return(currentPrice, purchasePrice)
        if stockReturn is None:
            continue
        if bestReturn is None or stockReturn > bestReturn:
            bestReturn = stockReturn
            bestStock = stock
    return bestStock

bestStock = best_performing_stock(stockInformation)
portReturnBest = portfolio_return(stockInformation[bestStock]["currentPrice"], stockInformation[bestStock]["purchasePrice"])
print()
print(f"Best Performing Stock: {bestStock} {portReturnBest:.2f}%")

