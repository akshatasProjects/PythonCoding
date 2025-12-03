# $150
# 12% = 12/ 100 = 0.12
# people = 5
# 150 * 0.12 = 18
# 150 + 18 = 168
# 168 / 5
# print ( 168 / 5) = 33.6

print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

calcPerc = tip / 100
bill = (bill * calcPerc) + bill
divide =  bill / people

print(round(divide, 2))







