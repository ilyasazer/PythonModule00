def ft_plant_age():
    Plant_Age = int(input("Enter plant age in days: "))
    if Plant_Age > 60:
        print("Plant is ready to harvest!")
    elif Plant_Age <= 60:
        print("Plant needs more time to grow.")
