print("WECOME TO THE MOVIE CHECKER")
print("Enter the name of the user:" )
a=input()

for i in range(1,20):
    print("*",end=" ")
print() 

print("enter your age :")
n=int(input(""))

for i in range(1,20):
    print("*",end=" ")
print()    

if n<18 or n==0:
    print("you are not allowed to watch movie")
    print("output : no")
    exit()
    
      
else:
    print('you are allowed to watch these movies')
    print("output : yes")

    print("select your movie type :")
    print("1.horror👻")
    print("2.romance❤️")
    print("3.action😎")
    print("4.drama😊")

for i in range(1,20):
    print("*",end=" ")
print()    

 
choice=int(input("enter your type"))

match choice:
    case 1:
        print("avalible horror movies:")
        print("1.IT")
        print("2.conjuring")
        print("3.baka")
    case 2:
        print("avalible romantic movie:")
        print("1.Arjun reddy")
        print("2.radha shyam")
        print("3.titanic")
    case 3:
        print("avalibale action movies ")
        print("1.Marco")
        print("2.Saalar")
        print("3.HIT 2")
    case 4:
        print("avalibale drama movies ")
        print("1.F2")
        print("2.snakranthiki vastunam")
        print("3.sudigadu")
    case _:
        print("invallid")

for i in range(1,20):
    print("*",end=" ")
print()
print("*****THANK YOU*****")

        
