name = 'Thandi'
income = 22500
rent = 6500
groceries = 3200
transport = 1800
airtime = 600
entertainment = 900
goal_percent = 10
total_expenses = rent + groceries + transport + airtime + entertainment
remaining_balance = income - total_expenses
savings_percent = remaining_balance / income * 100
goal_met = savings_percent >= goal_percent


print("=====================================================")
print("    PERSONAL FINANCE SUMMARY")
print("=====================================================")
print(f"Name:                  {name}")
print(f"Monthly Income:        R{income:,.2f}")
print (f"Total Expenses:        R{total_expenses:,.2f}")
print(f"Remaining Balance:     R{remaining_balance:,.2f}")
print(f"Savings Rate:          {savings_percent:.1f}%")
print(f"Savings Goal:          {goal_percent:.1f}%")
print(f"Goal Met:              {goal_met}")

name_b = "Lerato"
income_b = 15000
rent_b= 6000
groceries_b =  3500
transport_b = 2400
airtime_b = 800
entertainment_b = 1400
goal_percent_b = 10
total_expenses_b = rent_b + groceries_b + transport_b + airtime_b +entertainment_b
remaining_balance_b = income_b - total_expenses_b
savings_percent_b = remaining_balance_b / income_b * 100
goal_met_b = savings_percent_b >= goal_percent_b


print("=====================================================")
print("    PERSONAL FINANCE SUMMARY B")
print("=====================================================")
print(f"Name:                  {name_b}")
print(f"Monthly Income:        R{income_b:,.2f}")
print(f"Total Expenses:        R{total_expenses_b:,.2f}")
print(f"Remaining Balance:     R{remaining_balance_b:,.2f}")
print(f"Savings Rate:          {savings_percent_b:,.2f}%")
print(f"Savings Goal:          {goal_percent_b:,.2f}%")
print(f"Goal Met:              {goal_met_b}")
