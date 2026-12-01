import random
import math
import statistics
numbers = [random.randint(1, 100) for _ in range(100)]
mean_val = statistics.mean(numbers)#Среднее
median_val = statistics.median(numbers)
stdev_val = statistics.stdev(numbers)
sum_of_numbers = sum(numbers)
sqrt_val = math.sqrt(sum_of_numbers)
print(f"Среднее: {round(mean_val, 2)}, Медиана: {round(median_val, 2)}, "
      f"Стандартное отклонение: {round(stdev_val, 2)}, Корень из суммы: {round(sqrt_val, 2)}")