# Startup Valuation Analyzer

A Python-based financial analysis tool designed to help startup founders and investors evaluate business performance and investment opportunities using key startup metrics.

## Features

- Calculates implied startup valuation based on funding ask and equity offered.
- Computes profit margin using annual revenue and net profit.
- Estimates cash runway based on current cash reserves and monthly burn rate.
- Calculates revenue multiple for valuation benchmarking.
- Determines break-even requirements for sustainable operations.
- Interactive command-line interface for quick financial analysis.

## Technologies Used

- Python
- Financial Modeling
- Business Analytics
- Command-Line Interface (CLI)

## Metrics Calculated

### 1. Implied Valuation
Determines the startup's valuation based on investment sought and equity offered.

Formula:

```text
Valuation = Asking Price / (Equity Offered / 100)
```

### 2. Profit Margin

Measures profitability relative to revenue.

```text
Profit Margin = (Net Profit / Annual Revenue) × 100
```

### 3. Cash Runway

Estimates how long the startup can operate before exhausting available cash reserves.

```text
Runway = Cash in Bank / Monthly Burn Rate
```

### 4. Revenue Multiple

Evaluates valuation relative to annual revenue.

```text
Revenue Multiple = Valuation / Annual Revenue
```

### 5. Break-Even Estimate

Estimates the revenue required to sustain current operating expenses.

```text
Break Even Revenue = Annual Burn / Profit Margin
```

## Example

### Input

```text
Asking Price: 5000000
Equity Offered: 10
Annual Revenue: 2000000
Net Profit: 300000
Monthly Burn Rate: 100000
Cash in Bank: 1200000
```

### Output

```text
Implied Valuation = 50000000
Profit Margin = 15.0%
Runway = 12 months
Revenue Multiple = 25x
Break Even = 8000000
```

## Applications

- Startup valuation analysis
- Investment decision support
- Founder financial planning
- Venture capital screening
- Business performance evaluation

## Future Improvements

- Add graphical visualization of financial metrics.
- Generate downloadable financial reports.
- Support multiple valuation methodologies.
- Add benchmarking against industry averages.
- Build a web-based dashboard version.

## Learning Outcomes

This project demonstrates:

- Financial modeling concepts
- Business analytics implementation
- Mathematical computation in Python
- User input handling
- Command-line application development

## Author

**Shourya Mishra**

GitHub: https://github.com/Shouryamishra2007
