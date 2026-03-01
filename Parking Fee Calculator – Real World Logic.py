hours = int(input("enter the number of hours:"))
if hours < 0:
    print("invalid input")
elif hours ==0:
    print("your parking cost is 0")
elif hours <= 2:
    total_cost = hours*20
    print("your parking cost is", total_cost)
else:
    extra_hours = hours -2
    total_cost = ( 2 * 20 ) + (extra_hours * 15)
    print("your parking cost is", total_cost)
if total_cost > 300:
    print("you parking cost is more than 300")
    print("you spend too much time in parking")
    print("visit us again as soon as possible")