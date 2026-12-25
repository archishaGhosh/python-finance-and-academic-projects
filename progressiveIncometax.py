annual_taxable_income = float(input("Enter annual taxable income: $"))

if annual_taxable_income < 0:
    print("Invalid income cannot be negative")
    exit()


def calculate_tax(income):
    if income == 0:
        return 0
    if income  <= 10000:
        return 0.10 * income
    if income <= 40000:
        return 0.10 * 10000 + 0.15 * (income - 10000)
    if income <= 85000:
        return 0.10 * 10000 + 0.15 * 30000 + 0.22 * (income - 40000)
    if income > 85000:
        return 0.10 * 10000 + 0.15 * 30000 + 0.22 * 45000 + 0.30 * (income - 85000)

totalIncomeTax = calculate_tax(annual_taxable_income)
print(f"Total Income tax: ${totalIncomeTax:.2f}")

def after_tax_income(income, inctax):
    return income - inctax

afterTaxInc = after_tax_income(annual_taxable_income, totalIncomeTax)
print(f"After-Tax Income: ${afterTaxInc:.2f}")

def effective_tax_rate(income, tax):
    if income == 0:
        return 0
    else:
        return (tax / income) * 100

effectiveTR = effective_tax_rate(annual_taxable_income, totalIncomeTax)
print(f"Effective Tax Rate: {effectiveTR:.2f}%")