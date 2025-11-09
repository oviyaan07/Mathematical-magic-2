def sieveoferotostheines(num):
    prime=[True for i in range(num+1)]
    p=2
    while(p*p<=num):
        if prime[p]==True:
            for i in range(p*p,num+1,p):
                prime[i]=False
        p=p+1
    for p in range(2,num+1):
        if prime[p]==True:
            print(p)
num=int(input("enter your range: "))
print(f"following are the prime number between 1 and {num}:-")
sieveoferotostheines(num)