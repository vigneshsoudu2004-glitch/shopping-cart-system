product_list=["paint","shirt","fruits"]
cart_list=[]
order_list=[]
user_list=[]
while True:
    start=input("select your role:(admin/user)")
    if start == "admin":
        while True:
            admin=int(input(" select what you want (1.add product/2.update product/ 3.remove product / 4.veiw products /5. veiw users / 6.exit)"))
            
            if admin == 1:
                add = input(" enter what product are you adding ")
                product_list.append(add)
                
            elif admin == 2:
                index=int(input("enter the index number "))
                product=input(" enter what do you need to update:")
                product_list.insert(index,product)
            elif admin == 3:
                remove = input("enter which product want's remove from the product list")
                product_list.remove(remove)

            elif admin == 4:
                print(product_list)
            elif admin == 5:
                print(user_list)
            else:
                print("exiting form menu")
                break
    else:
        
        while True:
            user = int(input("select what you need (1.view product/ 2.add to cart/ 3.remove from cart / 4.view cart / 5.checkout /6. exit)"))
            if user == 1:
                print(product_list)

            elif user == 2:
                add=input("enter which item want's to add cart")
                if add in product_list:
                    cart_list.append(add)
                    print(add,"added into the cart")
                else:
                    print("please check it is not there in product")
            elif user == 3:
                 remove=input("enter which one you want to remove from the cartList:")
                 cart_list.remove(remove)
            elif user == 4:
                
                 print(cart_list)
            elif user == 5:
                name=input("enter your name")
                order_list.append(cart_list)
                print("your cart list:",order_list)
                cart_list.clear()
                user_list.append(name)
            else:
                print("exit")
                break

ch == input("shopping is completed (yes/no)")
if ch == "yes":
    print("thank you for shopping")
    





















        
