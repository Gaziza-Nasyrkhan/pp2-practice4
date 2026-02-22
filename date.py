#1
today_datetime = datetime.now()
five_days_ago = today_datetime - timedelta(days=5)
print("Subtract 5 days from today:")
print("Today       :", today_datetime)
print("5 days ago  :", five_days_ago)
print("-"*30)

#2
today_date = date.today()
yesterday = today_date - timedelta(days=1)
tomorrow = today_date + timedelta(days=1)
print("Yesterday, Today, Tomorrow:")
print("Yesterday   :", yesterday)
print("Today       :", today_date)
print("Tomorrow    :", tomorrow)
print("-"*30)

#3
now_with_micro = datetime.now()
no_microseconds = now_with_micro.replace(microsecond=0)
print("Remove microseconds from datetime:")
print("Now             :", now_with_micro)
print("No microseconds :", no_microseconds)
print("-"*30)

#4
date1 = datetime(2026, 2, 22, 12, 0, 0)
date2 = datetime(2026, 2, 20, 6, 30, 0)
difference = date1 - date2
seconds = difference.total_seconds()
print("Difference between two dates in seconds:")
print(f"Date1: {date1}")
print(f"Date2: {date2}")
print("Difference in seconds:", seconds)
print("-"*30)