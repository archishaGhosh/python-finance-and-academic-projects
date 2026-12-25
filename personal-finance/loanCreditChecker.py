credit_score = int(input("Enter credit score: "))
annual_income = int(input("Enter annual income: "))
monthly_debt_payments = int(input("Enter monthly debt payments: "))
monthly_housing_exp = int(input("Enter monthly housing expenses: "))

if annual_income <= 0 or credit_score < 300 or credit_score > 850 or monthly_debt_payments < 0 or monthly_housing_exp < 0:
    print("Invalid annual income or credit score or monthly debt payments or monthly housing expenses")
    exit()

monthly_income = annual_income / 12
#calculates debt-income ratio
def calculate_dti(d, h, inc):
    return (float(d + h)/inc * 100)

debtIncomeRatio = calculate_dti(monthly_debt_payments, monthly_housing_exp, monthly_income)
print(f"Debt-to-Income Ratio: {debtIncomeRatio:.2f}%")

def credit_rating(score):
    if 850>= score >= 750:
        return ("Excellent")
    elif score >= 670:
        return ("Good")
    elif score >= 600:
        return ("Fair")
    else:
        return ("Poor")

creditRate = credit_rating(credit_score)
print(f"Credit Rating: {creditRate}")

def loan_eligibility(score, dti):
    if score >= 750 and dti <= 35:
        return "Approved - Excellent"
    elif score >= 670 and dti <= 40:
        return "Approved - Standard"
    elif score >= 600 and dti <= 30:
        return "Conditional Approval"
    elif score < 600:
        return "Denied"
    else:
        return "Denied"

loanDecision = loan_eligibility(credit_score, debtIncomeRatio)
print(f"Loan Decision: {loanDecision}")
