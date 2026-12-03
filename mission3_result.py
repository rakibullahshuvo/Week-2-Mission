Total_Student=int(input("Koto jon student ache?: "))

total=0
highest=1
topper=""
passed=0
A_plus=0


for i in range(Total_Student):
    name=input("Student Name: ")
    marks=int(input("Total Marks koto: "))

    while marks <0 or marks > 100:
        marks=int(input("Marks vhul diyechen! \n sothik Marks den : "))

    if marks>=80:
        grade = "A+"
        gpa = "5.00"
    elif marks>=70:
        grade = "A"
        gpa= "4.00"
    elif marks >=60:
        grade = "A-"
        gpa = 3.50
    elif marks >= 50:
        grade = "B"
        gpa = "3.00"
    elif marks >= 40:
        grade = "C"
        gpa=2.00
    else:
        grade = "F"
        gpa = "0.00"

    print(name,marks,grade,gpa)

    toatl=total + marks

    if marks>=40:
        passed = passed + 1

    if marks > highest:
        highest =marks
        topper = name

if Total_Student > 0 :
    print(f"Average: {total/ Total_Student : .2f}")
    print ("Highest Mark peyeche :",topper,highest)
    print("Total Passed koreche ", passed)
    print("Failed koreche :",Total_Student - passed)
    print("A+ paise :", A_plus)
else:
    print("Kono student nai")
