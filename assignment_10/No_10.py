#Write a python script to display all prime numbers within a range 
start = 15
end = 45
for i in range (start,end):
    if i > 1:
        is_prime= True
        for m in range (2, int(i**0.5)+1):
            if i % m==0:
                is_prime = False
                break
        if is_prime:
            print(i)
