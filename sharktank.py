print("WELCOME FOUNDER")
print("-------------------------------------")

asking_price = float(input("Enter asking price: "))
equity_offered = float(input("Enter equity offered: "))
annual_revenue = float(input("Enter annual revenue: "))
net_profit = float(input("Enter net profit: "))
monthly_burn = float(input("Enter monthly burn rate: "))
cash_in_bank = float(input("Enter cash in bank: "))

print("-------------------------------------")
print("Calculating your result......")
print("-------------------------------------")

valuation = asking_price / (equity_offered / 100)
print("Implied Valuation = " + str(valuation))

profit_margin = (net_profit / annual_revenue) * 100
print("Profit Margin = " + str(profit_margin) + "%")

runway = cash_in_bank / monthly_burn
print("Runway = " + str(runway) + " months")

revenue_multiple = valuation / annual_revenue
print("Revenue Multiple = " + str(revenue_multiple) + "x")

break_even = (monthly_burn * 12) / (profit_margin / 100)
print("Break Even = " + str(break_even))

print("----------------------------------------")
print("Best of luck FOUNDER")