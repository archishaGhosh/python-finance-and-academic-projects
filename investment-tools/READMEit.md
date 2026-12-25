**Investment Analysis Tools**

**Overview**
This folder contains Python projects exploring investment growth and financial risk assessment.

I developed these programs to apply mathematical concepts to financial problems while strengthening my understanding of Python functions, conditional statements, and numerical calculations.

**1. Investment Return Calculator**
File: investmentReturnCalculator.py

Description: A Python program that calculates the future value of an investment using compound interest
The program accepts:
- initial investment amount
- annual interest rate (%)
- investment duration in years

It calculates
- future investment value
- total investment profit
The calculation assumes annual compounding with a constant interest rate and no additional contributions.

Mathematical Concepts
- compound interest
- exponential growth
- investment returns

Python Concepts
- functions and parameters
- return values
- floating-point calculations
- user input and formatted output

Future Improvements
- support monthly investment contributions
- allow users to select compounding frequency
- account for inflation
- generate investment growth visualizations
- compare multiple investment scenarios

**2. Investment Risk Assessment System**
File: investmentRiskAssesmentSystem.py

Description: A Python program that evaluates investments using expected annual returns, annual volatility, and investment duration.
The program accepts: 
- investment type: Stock, Bond, or Crypto
- expected annual return (%)
- annual volatility (%)
- investment duration in years

Features
- classifies investments into categories
- categorizes volatility as zero, low, moderate, high or very high
- calculates a return-to-risk ratio by dividing expected annual return by annual volatility
- classifies investments as attractive, moderate or unattractive using predefined thresholds
- categorizes investment horizons as short-term, medium-term, or long-term
The risk classifications and investment evaluations are simplified educational rules rather than validated investment recommendations.

Python Concepts
- conditional statements
- pattern matching
- functions and return values
- input validation
- numerical comparisons
- handling undefined calculations

Future Improvements
- calculate historical volatility using market data
- incorprate standard devaiton and portfolio variance
- introduce risk-adjusted performance metrics
- compare multiple investments
- visualize investment risk and returns

**Long Term Goals**
I plan to expand these projects as I develop my knowledge of statistics, probability and financial modeling.
Future versions may include NumPy, pandas and Matplotlib to support more advanced and graphical investment analysis.
