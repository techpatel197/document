#!/usr/bin/python3

while True:
    print("=======================================")
    print("1. insert value in empty list")
    print("2. insert value end of the list")
    print("3. insert value beginning of the list")
    print("4. insert value at specific index")
    print("5. get the list values")
    print("6. get specific value")
    print("7. Exit.")
    print("=======================================")

    # define empty list
    mylist = []
    choice = int(input("Enter your choice: "))

    # Infinite loop
    match choice:
            case 1:
                mylist.clear()
                count = int(input("how many values want to list: "))
                for val in range(count):
                    value = input("Enter the value: ")
                    mylist.append(value)
            case 2:
                value1 = input("Enter value at end: ")
                mylist.append(value1)
            case 3:
                value2 = input("Enter value at beginning: ")
                mylist.insert(0, value2)
            case 4:
                indx = input("Enter specific index to add value into list: ")
                value3 = input("Enter the value for specific index: ")
                mylist.insert(indx, value3)
            case 5:
                print("==============================================")
                print("Show list values")
                print(mylist)
                print("==============================================")
            case 6:
                print("==============================================")
                print("Get the specific value of list")
                index1 = input("Enter index to get the value: ")
                print(mylist[index1])
                print("==============================================")
            case 7:
                print("Thank You ! Bye !")
                break
            case _:
                print(f"Invalid Choice {choice}")

