**Finance and Quantitative Analysis**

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

**3. Stock Portfolio Tracker**
File: stockPortfolioTracker.py

Description: A Python program that tracks stock investments and calculates overall portfolio performance.
The program accepts:
- Number of stocks owned
- Stock ticker symbols
- Number of shares per stock
- Purchase price per share
- Current price per share

Features
- Stores stock information using nested dictionaries
- Calculates total investment and current portfolio value
- Calculates total profit/loss and portfolio percentage return
- Identifies the best-performing stock based on percentage return
- Validates stock quantities and prices

Python Concepts
- Functions and return values
- Nested dictionaries
- For loops and iteration
- Conditional statements
- Input validation
- Arithmetic operations and percentage calculations

Future Improvements
- Support fractional shares and decimal stock prices
- Implement exception handling for invalid inputs
- Retrieve real-time stock prices using financial APIs
- Track portfolio performance over time

**4. Stock Price Trend Analyzer**
File: stockPriceTrendAnalyzer.py

Description: A Python program that analyzes historical stock closing prices and identifies basic price trends.
The program a:ccepts
- Stock ticker symbol
- Number of days to analyze
- Daily stock closing prices entered manually

Features
- Stores daily closing prices using a list.
- Calculates average, highest, and lowest stock prices.
- Calculates overall percentage return.
- Counts days with increasing and decreasing prices.
- Classifies stock trends as bullish, bearish, or neutral.
- Validates closing prices and the number of days entered.

Python Concepts
- Functions and return values
- Lists and indexing
- For loops and `range()`
- Conditional statements
- Arithmetic operations and percentage calculations
- Input validation

Future Improvements
- Retrieve historical stock prices automatically using financial APIs.
- Visualize price trends using charts.
- Calculate moving averages and volatility.
- Expand analysis using pandas and NumPy.


**Long Term Goals**
I plan to expand these projects as I develop my knowledge of statistics, probability and financial modeling.
Future versions may include NumPy, pandas and Matplotlib to support more advanced and graphical investment analysis.
