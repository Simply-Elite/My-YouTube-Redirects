#To print prime numbers upto 100

for i in range(2,101) :
    is_prime = True
    for a in range(2,i) :
        if i%a == 0 :
            is_prime = False
            break
    if is_prime == True :
        print(i)

#thanks!
