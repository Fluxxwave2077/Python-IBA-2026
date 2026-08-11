def is_year_leap(year):
    # Проверяем: год делится на 400
    # или делится на 4, но не делится на 100
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


test_data = [1500, 1900, 2000, 2016, 1987]
test_results = [False, False, True, True, False]

for year, result in zip(test_data, test_results):
    if is_year_leap(year) == result:
        print(year, 'is leap? ->', result)
    else:
        print(year, 'from your func ->', is_year_leap(year),
              'but expected ->', result)