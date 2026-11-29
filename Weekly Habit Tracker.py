habit_info = ("playing" , True , 7 , 70)
print(habit_info)

weekly_habit = (1 , 0 , 1 , 1 , 0 , 1 , 1)
print(weekly_habit)

print("No. of day's info : " , len(weekly_habit))

print("Status of day 1 : " , weekly_habit[0])
print("Status of day 4 : " , weekly_habit[3])

first_three_days = weekly_habit[0 : 3]
print("First Three Days : " , first_three_days)

weekend_days = weekly_habit[5 : 7]
print("Weekend Days : " , weekend_days)

weekly_habit = weekly_habit + (1,)
print("After adding one more day : " , weekly_habit)

completed = weekly_habit.count(1)
missed = weekly_habit.count(0)

print("Completed Days : " , completed)
print("Missed Days : " , missed)

done = 0
not_done = 0

for i in range(0 , 7):
    if weekly_habit[i] == 1 :
        done += 1
    else :
        not_done += 1 

if done > not_done :
    print("great Habit Progress")
else :
    print("Try to be more consistent")

print("==========================================================================================================================================")
print("==============Weekly Habit Progress=================")
print("Activity Name : " , habit_info[0])
print("Weekly HAbit : " , weekly_habit)
print("Completed : " ,done)
print("Missed : " , not_done)
print("+++++++++++++++++++++++++++++++++")