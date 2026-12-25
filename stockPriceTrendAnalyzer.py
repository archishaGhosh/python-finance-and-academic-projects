stock = input("Enter stock ticker: ").upper()
days = int(input("How many days of stock data do you want to analyze? "))

if days < 2:
    print("Invalid, at least 2 days are required for trend analysis.")
    exit()

closingPrices = []
for i in range(days):
    price = float(input(f"Day {i+1} price: "))
    if price <= 0:
        print("Invalid closing price must be positive")
        exit()
    closingPrices.append(price)


print("\n==== STOCK ANALYSIS ====\n")

print(f"Stock: {stock}\n")

def average_price(prices):
    total = 0.0
    for price in prices:
        total += price
    return total / len(prices)


def highest_price(prices):
    highP = None
    for price in prices:
        if highP is None or price > highP:
            highP = price
    return highP


def lowest_price(prices):
    lowP = None
    for price in prices:
        if lowP is None or price < lowP:
            lowP = price
    return lowP


def overall_return(prices):
    return ((prices[len(prices) - 1] - prices[0]) / prices[0]) * 100


def days_increased(prices):
    total = 0
    for i in range(len(prices) - 1):
        if prices[i] < prices[i+1]:
            total += 1
    return total

def days_decreased(prices):
    #cannot return len(prices) - 1 - days_increased(prices) since some days might have unchanged prices
    total = 0
    for i in range(len(prices) - 1):
        if prices[i] > prices[i+1]:
            total += 1
    return total


def classify_stock(prices):
    stockReturn = overall_return(prices)
    if stockReturn > 5:
        return "Bullish"
    elif stockReturn < -5:
        return "Bearish"
    else:
        return "Neutral"


avgPrice = average_price(closingPrices)
highPrice = highest_price(closingPrices)
lowPrice = lowest_price(closingPrices)
overallReturn = overall_return(closingPrices)
daysInc = days_increased(closingPrices)
daysDec = days_decreased(closingPrices)
stockClass = classify_stock(closingPrices)

print(f"Average Price: ${avgPrice:.2f}")
print(f"Highest Price: ${highPrice:.2f}")
print(f"Lowest Price: ${lowPrice:.2f}")
print()
print(f"Overall Return: {overallReturn:.2f}%")
print()
print(f"Days Increased: {daysInc}")
print(f"Days Decreased: {daysDec}")
print()
print(f"Trend: {stockClass.upper()}")



