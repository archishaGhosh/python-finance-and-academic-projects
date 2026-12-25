loan_principal = float(input("Enter loan principal: "))
annual_interest_rate = float(input("Enter annual interest rate (%): "))
loan_duration = int(input("Enter loan duration(years): "))

if annual_interest_rate <= 0 or loan_duration <= 0 or loan_principal <= 0:
    print("Invalid input, all values must be positive")
    exit()

monthly_interest_rate = annual_interest_rate/ (100*12)
num_monthly_payments = loan_duration * 12

def monthly_payment(principal, rate, n):
    growth_factor = pow(1+rate,n)
    return ((principal * rate * growth_factor) / (growth_factor - 1))

monthlyPayment = monthly_payment(loan_principal, monthly_interest_rate, num_monthly_payments)

def total_repaid(M, n):
    return M * n

totalRepaid = total_repaid(monthlyPayment, num_monthly_payments)

def total_interest(TR, principal):
    return TR - principal

totalInterest = total_interest(totalRepaid, loan_principal)

print(f"Loan Principal: ${loan_principal:.2f}")
print(f"Monthly Payment: ${monthlyPayment:.2f}")
print(f"Total Repayment: ${totalRepaid:.2f}")
print(f"Total Interest Paid: ${totalInterest:.2f}")

