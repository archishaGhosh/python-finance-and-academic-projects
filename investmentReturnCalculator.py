initial_investment = float(input("Enter initial investment: "))
annual_interest_rate = float(input("Enter annual interest rate: "))
num_years = int(input("Enter investment duration (years): "))

def futureInvestmentVal(principal, rate, years):
    return principal * pow((1 + (rate)/100), years)

futInvValue = futureInvestmentVal(initial_investment, annual_interest_rate, num_years)

totalProfit = float(futInvValue - initial_investment)

print("\n")
print(f"Initial Investment:  ${initial_investment:.2f}")
print(f"Future value: ${futInvValue:.2f}")
print(f"Total Profit: ${totalProfit:.2f}")
