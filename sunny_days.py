# number_of_days = int(input())

days = ['P','S','S','S','S','P','S','S']
streak = 0
P_count = 0
longest_streak = 0
start_index = 0

# if number_of_days > 0:
#     for i in range(number_of_days):
#         day = input()
#         days.append(day)

i = 0
while i < len(days):
    day = days[i]
    if day == "S":
        streak += 1
    else:
        P_count += 1

    if days[i-1] == "P":
            start_index = i

    if streak > longest_streak:
            longest_streak = streak

    if P_count > 1 and i < len(days)-1:
        streak = 0
        P_count = 0
        if days[i+1] == "S":
            i = start_index-1
    
    i += 1

print(longest_streak+1)