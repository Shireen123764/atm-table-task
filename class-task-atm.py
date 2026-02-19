control = True
while control:
    card=int(input("Insert Your Card:\n1. Insert Card \n2.Card Error: Enter your Choice:"))
    if card == 1:
         chance=3
         while chance >0:
             pin=int(input("enter your pin:"))
             if pin == 1234:
                print("\n Welcome to the ATM")
                control = False
                menu=int(input("what do you want to do:\n1. fast cash \n2. withdraw \n3.balance Inquiry \n4. exit \nEnter Choice:"))
                if menu == 1:
                    print("proceed to fast cash....")
                elif menu == 2:
                    print("proceed to withdrawal....")
                elif menu == 3:
                    print("your balance is 100000")
                else:
                    print("exiting...")
                break
             else:  
                  chance -=1
                  print(f"wrong pin! {chance} left chance.")
                  
         else:                   
            print("card has been captured")
            
            
    else:
         print("card error")
         rerun=int(input("do you want to Insert card again?\n 1. yes \n2. No"))
         if rerun== 1:
             continue
                   
         else:
            print(" Thank you for visiting us!")
            break
                   
                   