#!/usr/bin/python3

movieslist = list()
num = int(input("How many movies you have: "))

for item in range(num):
    movie = str(input(f"Enter movie {item+1}: "))
    movieslist.append(movie)

print(movieslist)
