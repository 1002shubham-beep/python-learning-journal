import datetime

# date = datetime.date(1845,12,11)
# time = datetime.time(12,30,5)

# today = datetime.date.today()
# now = datetime.datetime.now()

# now = now.strftime("%H:%M:%S %d-%m-%Y") 

# print(date)
# print(time)
# print()
# print(today)
# print(now)

# Exercise

target_datetime=datetime.datetime(2020,2,10,21,0,0)
# target_datetime = target_datetime.strftime("%H:%M:%S %d-%m-%Y")
current_datetime=datetime.datetime.now()
# current_datetime=current_datetime.strftime("%H:%M:%S %d-%m-%Y")

if target_datetime<current_datetime:
    print(f"{target_datetime} has passed")
else:
    print(f"{target_datetime} has not passed")
