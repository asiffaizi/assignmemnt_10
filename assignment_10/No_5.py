#Write a python script to print table of user’s choice
n= int(input("enter the table you want to print :"))
for i in range(1,11):
    multiple=n*i
    print(f"{n} x {i} = {multiple}")
