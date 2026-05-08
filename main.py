import wheather_app as wa
try:
    while True:
        print('''
1.Search Your Division Temperature
2.Exit''')
        inp=input("Enter Your Choice :")
        if inp=="1":
            Divison=input("Enter Division :").capitalize()
            obj=wa.Weather(Divison)
            obj.tempreture()
            obj.wind_speed()
            obj.wind_direction()
            obj.condition()
        elif inp=="2":
            break
        else:
            print("Invalid Choice ")
except ValueError as v:
    print(v)
