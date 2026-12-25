**Financial Calculators and Utilities**

**Overview**
This folder contains four Python programs designed to explore personal finance calculations and financial decision-making.
I developed these projects to strengthen my understanding of Python fundamentals while applying mathematical formulas and conditional logic to financial problems.

**1. Loan Credit Checker**
File:loanCreditChecker.py

Description: A Python program that evaluates a hypothetical loan applicant using their credit score, annual income, monthly debt payments, and housing expenses.

Features
- Accepts financial information from users.
- Validates credit scores within the range of 300–850.
- Calculates the debt-to-income ratio (DTI).
- Categorizes credit ratings as Excellent, Good, Fair, or Poor.
- Generates a simulated loan eligibility decision based on predefined credit score and DTI thresholds.

Python Concepts
- Functions and return values
- Conditional statements
- Comparison operators
- Input validation
- Percentage calculations

Future Improvements
- Introduce additional financial eligibility criteria.
- Allow configurable credit score and DTI thresholds.
- Provide explanations for eligibility decisions.
- Improve input validation and exception handling.
- Compare different hypothetical lending scenarios.

Note: This program uses simplified, self-defined eligibility rules and does not represent an actual lender's underwriting process.

**2. Loan Repayment Calculator**
File: loanRepaymentCalculator.py

Description: A Python program that calculates fixed monthly payments for a loan using its principal, annual interest rate, and repayment duration.

Features
- Calculates monthly loan payments.
- Calculates total repayment over the loan term.
- Determines total interest paid.
- Validates that principal, interest rate, and duration are positive.
The calculator assumes a fixed interest rate and equal monthly payments throughout the loan term.

Python Concepts
- Functions
- Mathematical formulas
- Exponentiation
- Floating-point calculations
- Input validation
- Formatted output

Future Improvements
- Generate monthly amortization schedules.
- Support additional principal payments.
- Compare different loan durations.
- Calculate potential interest savings.
- Visualize principal and interest payments over time.

**3. Personal Finance Calculator**
File: personalFinanceCalculator.py

Description: A Python program that calculates monthly expenses, savings, and savings rates based on user-provided financial information.

Features
- Accepts monthly income.
- Collects housing, food, and transportation expenses.
- Calculates total monthly expenses.
- Determines monthly savings.
- Calculates savings as a percentage of income.

Python Concepts
- Functions and parameters
- Return values
- Arithmetic operations
- User input
- Percentage calculations

Future Improvements
- Add customizable expense categories.
- Support monthly expense tracking.
- Store financial records using CSV files.
- Generate spending breakdown charts.
- Set savings goals and monitor progress.
- Improve handling of zero income and invalid inputs.

**4. Progressive Income Tax Calculator**
File: progressiveIncomeTax.py

Description
A Python program that calculates income tax using a simplified progressive tax system.
The program applies different marginal tax rates to portions of taxable income.

Features
- Accepts annual taxable income.
- Applies progressive tax brackets.
- Calculates total income tax.
- Determines after-tax income.
- Calculates the effective tax rate.
- Rejects negative income values.

Tax Brackets Used
Taxable Income Portion -- Marginal Tax Rate
$0–$10,000 -- 10% 
$10,000–$40,000 -- 15% 
$40,000–$85,000 -- 22% 
Above $85,000 -- 30% 
These brackets are hypothetical and are not intended to represent current federal or state tax laws.

Python Concepts
- Conditional statements
- Functions
- Progressive calculations
- Percentage calculations
- Input validation

Future Improvements
- Support configurable tax brackets.
- Compare marginal and effective tax rates.
- Provide a breakdown of taxes paid within each bracket.
- Introduce additional hypothetical tax scenarios.
- Visualize progressive taxation.
- Explore real-world tax calculations using verified tax rules.


**5. Bank Account Transaction Simulator**
File: bankAccountTransactionSimulator.py

Description: A Python-based banking simulator that allows users to perform basic financial transactions while ensuring proper input validation and error handling.

Features
- Deposit money into an account
- Withdraw money with insufficient-funds protection
- Check the current account balance
- Validate user inputs and handle invalid transactions
- Interactive menu for continuous transactions

Python Concepts
- Functions and return values
- Exception handling (try, except, else)
- Raising exceptions (raise ValueError)
- Conditional statements and match-case
- While loops
- User input validation
- Formatted strings (f-strings)

How the program works
1. The program initializes an account balance of $1,000.
2. Users select an operation from the banking menu.
3. The program validates transaction amounts.
4. Valid transactions update the account balance.
5. Invalid transactions display an error without changing
   the balance.
6. The program continues until the user chooses to exit.

Future Improvements
- Support multiple bank accounts
- Add transaction history
- Implement account authentication
- Save account balances using file handling

**Long-Term Goals**
I plan to expand these programs by introducing data storage, improved input validation, financial visualizations, and more advanced financial modeling techniques.
