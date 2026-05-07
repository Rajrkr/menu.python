balance = 500

while True:
    print("--- Wallet System ---")
    print("1. Check Balance")
    print("2. Purchase Item")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current balance: ₹", balance)

    elif choice == "2":
        store = input("Enter store name: ")
        item = input("Enter item name: ")
        price = int(input("Enter price of one item: ₹"))
        no = int(input("Enter quantity: "))

        total = price * no

        print("Total price = ₹", total)

        

        
       
        if price <= balance:
            balance = balance-total
            total2=balance
           
            print("Remaining balance: ₹", total2)
        else:
            print(" Not enough money!")

    elif choice == "3":
        print("Exiting")
        break

    else:
        print("Invalid choice!")
