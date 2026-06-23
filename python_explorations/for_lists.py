grocery_list = []

while True:
    groceries = input("What item do you need from the store? ")
    grocery_list.append(groceries)

    view_list = input("Would you like to see your grocery list? (y/n) ").lower()

    if view_list == "y":
        for item in grocery_list:
            print(item)
    elif view_list == "n":
        more = input("Do you need anything else? (y/n) ").lower()
        if more == "y":
            continue
        elif more =="n":
            print("Here is your completed grocery list:")
            for item in grocery_list:
                print(item)
            break
        else:
            print("Please select Y or N")
    else:
        print("Please select Y or N")
