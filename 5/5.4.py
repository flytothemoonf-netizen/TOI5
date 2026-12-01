import random
import datetime
import array
today = datetime.datetime.now()
dates_list = []
for _ in range(10):
    random_days_ago = random.randint(0, 1825)
    random_date = today - datetime.timedelta(days=random_days_ago)
    dates_list.append(random_date.date())
dates_list.sort()
dates_array = array.array('u', [str(d) for d in dates_list])
print("Разница между парами соседних дат:")
for i in range(len(dates_list) - 1):
    date1 = dates_list[i]
    date2 = dates_list[i + 1]
    delta = date2 - date1
    print(f"Разница между {date1} и {date2}: {delta.days} дней")