import datetime
day,month,year=map(int,input().split())
days=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
print(days[datetime.date(year,month,day).weekday()])