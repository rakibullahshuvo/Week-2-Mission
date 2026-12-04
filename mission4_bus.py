# Bus Counter Ticket system
total_seat = 40

print("1. Ticket Katun")
print("2. Koto seat availabel ache")
print("3. Ajker koto ticket bikri holo")
print("4. Counter Bondho Korun")

while True:
    choice =int(input("Option select korun : "))
    if choice >=1 and choice <=4:
        break
    print("Sothik option select korun")

print("\n")

if choice == 1:
    ticket = int(input("Koyti Ticket Lagbe? :"))

    if ticket <=0:
        print("\n")
        print("Sothik songkha din :")
    elif ticket > total_seat:
        print("\n")
        print("Sorry! Only",total_seat,"ta seat baki")
    else:
        while True:
            types = input ("Jatri(1 =Sadharon, 2 = Student, 3 = Children)")
            if types =="1" or types =="2" or types =="3":
                break
            print("Sothik option din ")
        price = ticket * 550
        bill = price

        if types == "2":
            bill = price - price * 20 //100
        if types == "3":
            bill = price -price * 50 // 100
        if ticket >= 5:
            bill = bill - 100

        print("\n")
        print("Total amount:",price, "Taka")
        print("Dite hobe:", bill ,"Taka")
        print("Baki seat :", total_seat -ticket)

        if total_seat - ticket == 0:
            print("Housefull!")
elif choice == 2 :
    print("Baki seat", total_seat)

elif choice == 3 :
    print("Ticket Bikri:0")
    print("Total Taka : 0")

else:
    print("Counter Bondho holo")            



