#!/usr/bin/python3

empIDlist = []
count = int(input("How many employee have in: "))

for eid in range(count):
    empid = int(input(f"Enter Employee {eid+1} ID: "))
    empIDlist.append(empid)

print(empIDlist)

