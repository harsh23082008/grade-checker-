print("hey whats your good name ?")
name = input()
print("hii",name )
print("lets check your grade  ")

marks=int(input("how much marks you have obtained ??\n"))


if marks>=90:
    print("grade = A ")
elif marks < 90 and marks >= 80:
    print("grade = B")
elif marks < 80 and marks >= 70:
    print("grade = C")
elif marks < 70 and marks >= 60:
    print("grade = D") 
else:
    print("need improvement  ")
