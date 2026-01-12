movie_rating = {}
count = int(input("Enter how many movie you wanna rating: "))

for item in range(count):
    movie = input(f"Enter movie {item+1} name: ")
    rate = float(input(f"Enter How much rate you want to give out of 10: "))

    movie_rating[movie] = rate

print(movie_rating)
