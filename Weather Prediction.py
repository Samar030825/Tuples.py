print("====WEATHER PREEDICTION====")
weather = [1 , 0 , 0 , 0 , 1 , 1 , 0]

rainy_day = 0
sunny_day = 0
for i in range(0 , 7):
    if (weather[i]) == 0:
        rainy_day +=1

    else:
        sunny_day += 1

if sunny_day>rainy_day :
    print("Good Weather")
else :
    print("Bad weather")

