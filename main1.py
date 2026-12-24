def login():
    print("*"*10 + " " + "Login Page" + " " + "*"*10)
    username=input("Enter username: ")
    password=input("Enter password: ")
    if username == "riya" and password == "riya123":
        print("*"*30+"\n")
        print(f"Login successful! --WELCOME {username}--\n")
        print("*"*30+"\n")
    else:
        print("*"*30+"\n")
        print("Invalid username or password.")
        print("*"*30+"\n")
        exit()
    

def cart():
    count=0

    cart_items=[]
    total_price=0
    while count<1:
        print("+"*10 + " " + "YOUR CART" + " " + "+"*10)
        choice=input("1.ADD \n2.SHOW \n3.BUY NOW \n4.ADD TO CART \n5.EXIT \nEnter Your Choice:")
        print("+"*10 + " " + "YOUR CART" + " " + "+"*10)
        if choice=="ADD" or choice=="add":
            print("="*30)
            print("Available Categories:")
            category=["1.Stationery","2.Electronics","3.Clothing"]
            print(category)
            num=input("Enter your Category Number:")
            if num=="1":
                availible_items={"pen":10,"pencil":5,"eraser":15,"geometry box":150}
                print(f"Available Items in Stationery: {availible_items}")
                item=input("Enter your Item:")
                if item in availible_items:
                     cart_items.append(item)
                     total_price += availible_items[item]
                     print(f"{item} added to cart. Total price: {total_price}\n")
                else:
                    print("Item not available.\n")

            elif num=="2":
                availible_items={"earphones":100,"keyboard":300,"mouse":250,"monitor":10000}
                print(f"Available Items in Electronics: {availible_items}")
                item=input("Enter your Item:")
                if item in availible_items:
                    cart_items.append(item)
                    total_price += availible_items[item]
                    print(f"{item} added to cart. Total price: {total_price}\n")
                else:
                    print("Item not available.\n")
            elif num=="3":
                availible_items={"t-shirt":200,"jeans":450,"jacket":300,"shoes":1200}
                print(f"Available Items in Clothing: {availible_items}")
                item=input("Enter your Item:")
                if item in availible_items:
                    cart_items.append(item)
                    total_price += availible_items[item]
                    print(f"{item} added to cart. Total price: {total_price}\n")
                else:
                    print("Item not available.\n")
            print("\n"+"="*30)
        elif choice=="SHOW" or choice=="show":
            print("="*30)
            print(f"\nAll Items in cart: {cart_items}\n")
            print(f"Total price: {total_price}\n")
            print("="*30)
        elif choice=="Buy Now" or choice=="buy now" or choice=="BUY NOW" or choice=="Buy now":
            print("+"*10 + " Billing Page "  + "+"*10)
            print(f"Total price: {total_price}")
            print("Payment successful. Thank you for shopping!")
            print("+"*30+"\n")
            print("+"*10 + " Summary Page " + "+"*10)
            print ("-"*10+"ITEMS PURCHASED"+"-"*10)
            print(f"Items in cart: {cart_items}")
            print(f"Total price: {total_price}")
            print("="*30+"\n")
        elif choice=="Add to cart" or choice=="add to cart" or choice=="ADD TO CART" or choice=="Add To Cart":
            print("="*30)
            print(f"\nAll Items in cart: {cart_items}\n")
            print("="*30)
        elif choice=="EXIT" or choice=="exit" or choice=="Exit":
            print("\n"+"*"*30)
            print("\n\tTHANK YOU")
            print("\n"+"*"*30)
            count= count+1
    


login()
cart()