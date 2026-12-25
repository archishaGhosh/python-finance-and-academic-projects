def totalExpenses():
    housing = float(input("Enter housing expenses: "))
    food = float(input("Enter food expenses: "))
    transportation = float(input("Enter transportation expenses: "))
    return housing + food + transportation

def savings(income, expenses):
    return income - expenses

income = float(input("Enter monthly income: "))
expenses = totalExpenses()
monthly_savings = savings(income, expenses)

print("\n")
print(f"Total expenses: ${expenses:.2f}")
print(f"Monthly savings: ${monthly_savings:.2f}")

savings_rate = (savings(income, expenses) /income) * 100

print(f"Savings rate: ${savings_rate:.2f}%")