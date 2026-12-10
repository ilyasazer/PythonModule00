def ft_water_reminder():
    Ndays = int(input("Days since last watering: "))
    if Ndays > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
