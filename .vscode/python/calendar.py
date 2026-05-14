import calendar
year=int(input("Enter the year:"))
for month in range(1,13):
    cal=calendar.month(year,month)
    print(cal)