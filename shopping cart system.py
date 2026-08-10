product_list=["paint","shirt","fruits"]
price_list=[600,300,50]
quntity_list=[2,3,4]
order_list=[]
user_list=[]
while True:
    cart_list=[]
    qyt_list=[]
    amt_list=[]
    start=input("select your role:(admin/user/done)")
    if start=="done":
        print("thank you for shopping")
    print()
    if start == "admin":
        while True:
            admin=int(input(" select what you want (1.add product/2.update product/ 3.remove product / 4.veiw products /5. veiw users / 6.exit)"))
            
            if admin == 1:
                add = input(" enter what product are you adding ")
                price=int(input("enter the price:"))
                quntity=int(input("enter the quntity:"))
                price_list.append(price)
                product_list.append(add)
                quntity_list.append(quntity)
                print()
            elif admin == 2:
                index=int(input("enter the index number "))
                product=input(" enter what do you need to update:")
                price=int(input("enter the price"))
                quty=int(input("enter quntity"))
                price_list.insert(index,price)
                product_list.insert(index,product)
                quntity_list.insert(index,quty)
                print()
                
            elif admin == 3:
                    remove = input("enter which product want's remove from the product list")
                    if remove in product_list:
                        index=product_list.index(remove)
                        product_list.pop(index)
                        price_list.pop(index)
                        quntity_list.pop(index)
                    print()
            elif admin == 4:
                for i in zip(product_list,          price_list,         quntity_list   ):
                    print(i)
                    print()
            elif admin == 5:
                print(user_list)
                print()
            else:
                print("exiting form menu")
                break
    else:
        while True:
            user = int(input("select what you need (1.view product/ 2.add to cart/ 3.remove from cart / 4.view cart / 5.checkout /6. exit)"))
            if user == 1:
                for i in zip(product_list,price_list,quntity_list):
                    print(f'{i[0]: <7}{i[1]: <3} {i[2]: <10}')

            elif user == 2:
                add=input("enter which item want's to add cart")
                qyt=int(input("enter how many you want"))
                if add in product_list:
                    index=product_list.index(add)
                    if qyt<=quntity_list[index]:
                        qyt_list.append(qyt)
                        cart_list.append(product_list.pop(index))
                        amt_list.append(qyt*(price_list.pop(index)))
                    else:
                        print("that much quntity is not there")
                else:
                    print("stock is not there")
                    
                        
                
            elif user == 3:
                 remove=input("enter which one you want to remove from the cartList:")
                 if remove in cart_list:
                     index=cart_list.index(remove)
                     cart_list.pop(index)
                     amt_list.pop(index)
                     qyt_list.pop(index)
                 else:
                     print("check the item it is not there in the cart list:",remove)
                  
            elif user == 4:
                print("product:",*cart_list)
                print("price:",*amt_list)
                print("quntity",*qyt_list)
            
                print()
            elif user == 5:
                name=input("enter your name")
                print()
                print("=="*5,"your bill","=="*5) 
                order_list.append(cart_list)
                print("customer:",name)
                print("order:",*order_list)
                cart_list.clear()
                user_list.append(name)
                print("total amount:",*amt_list)
    
            else:
                print("exit")
                break
 


  


  




















        
