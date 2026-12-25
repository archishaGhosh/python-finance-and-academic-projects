from re import match


investment_type = input("Enter investment type: ").strip().upper()
exp_annual_return = float(input("Enter expected annual return (%): ").strip())
annual_volatility = float(input("Enter annual volatility (%): ").strip())
investment_duration = int(input("Enter investment duration (years): ").strip())

if investment_type != "STOCK" and investment_type != "BOND" and investment_type != "CRYPTO":
    print("Invalid type. Enter stock, bond or crypto")
    exit()

if annual_volatility < 0 or investment_duration < 0:
    print("Invalid input. Volatility and duration cannot be negative")
    exit()

print("\n----- INVESTMENT ANALYSIS -----\n")

def investment_category(invType):
    match invType:
        case "STOCK":
            return "Equity Investment"
        case "BOND":
            return "Fixed-Income Investment"
        case "CRYPTO":
            return "Cryptocurrency Investment"
        case _:
            return "Invalid Investment Type"

investmentCateg = investment_category(investment_type)
print(f"Investment category: {investmentCateg}")

def classify_volatility(vol):
    if vol == 0:
        return "Zero volatility"
    if vol < 10:
        return "Low"
    elif 10 <= vol < 20:
        return "Moderate"
    elif 20 <= vol < 35:
        return "High"
    else:
        return "Very High"

volatilityRisk = classify_volatility(annual_volatility)
print(f"Volatility Risk: {volatilityRisk}")

def calculate_risk_ratio(expReturn, vol):
    if vol == 0:
        return None #here None represents the absence of value in Python
    else:
        return float(expReturn / vol)

risk_ratio = (calculate_risk_ratio(exp_annual_return, annual_volatility))

#if risk_ratio is None, it means vol = 0, ret-risk is undefined, invest eval = not evaluable, 
if risk_ratio is None:
    print("Return-to-Risk Ratio: Undefined")
    print("Investment Evaluation: Cannot evaluate")
else:
    print(f"Return-to-Risk Ratio: {risk_ratio:.2f}")

def evaluate_investment(riskR):
    if riskR >= 1.0:
        return "Attractive"
    elif 1.0 > riskR >= 0.5:
        return "Moderate"
    else:
        return "Unattractive"

investmentEvaluation = evaluate_investment(risk_ratio)
print(f"Investment Evaluation: {investmentEvaluation}")

def investment_horizon(years):
    if years < 3:
        return "Short-Term"
    elif years <= 7:
        return "Medium-Term"
    else:
        return "Long-Term"

invHorizon = investment_horizon(investment_duration)
print(f"Investment Horizon: {invHorizon}")

