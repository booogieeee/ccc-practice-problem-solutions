donuts = input()
events = int(input())
actions = ""

if events > 0:
    for i in range(events):
        total_donuts = eval(donuts+actions)
        while total_donuts > 0:
            operator = input()
            amount = input()
            actions += operator
            actions += amount
            break

if total_donuts >= 0:
    print(eval(donuts+actions))