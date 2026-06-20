"""
Program: Budget Calculator
Author: Jonathan Wilding

Description: Calculates a budget to determine leftover savings after expenses
"""
income = float(input("What is the monthly income? "))
utilities = float(input("What's the price for utilities? "))
internet = float(input("What is the price for internet? "))
health_insurance = float(input("What's the price for health insurance? "))
dental_insurance = float(input("What's the price for dental? "))
car_insurance = float(input("What is the cost of car insurance? "))
groceries = float(input("What is the estimated cost of groceries? "))
gas = float(input("What is the estimated cost for gasoline? "))
phone = float(input("What's the cost of the phone bill? "))
subscriptions = float(input("What is the total price of subscriptions? "))
tithing = income / 10

expenses = utilities + internet + health_insurance + dental_insurance + subscriptions + groceries + gas + phone + tithing

savings = income - expenses

print()
print("Tithing: {:.2f}".format(tithing))
print("Leftover savings: {:.2f}".format(savings))