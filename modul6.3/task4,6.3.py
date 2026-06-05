city1 = input()
city2 = input()
city3 = input()

min_city = min(city1, city2, city3, key=len)
max_city = max(city1, city2, city3, key=len)

print(min_city)
print(max_city)