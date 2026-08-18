import random
a= random.randint(10,50)

print("Guess the number between 10 to 50")
print("You have 3 chances")
x=a%2
e=a%100
f=e//10
u=a-5
v=a+5
def hint(a):
    if a%2 == 0:
        print("Number is Even")
    else:
        print("Number is Odd ")
def hintques():
    print("what you want to know:")
    print("4:Number is even or odd")
    print("5:First digit of the number")
    print("6:Middle no. among number upto 10")
    t=input("")
    if t=="4":
        hint(a)
    if t== "5":
        print("First digit of the number is",f)
    if t=="6":
        print("Number is between",u,"to",v)

print("Want Hint..?")
print("If yes type 1")
print("If No type 0")
print("In next chance type 2")
c=int(input(""))
reward=3000
r=0
ch=3
q=c
if c==1:
    r=r+1
    hintques()
while(ch>0):
    b=int(input("Enter your guess:"))
    if b>50:
        print("Wrong attempt! Number should be between 10 to 50")
        continue

    
    ch=ch-1
    
    if b==a:
        if r == 0:
            reward = 3000
        elif r == 1:
            reward = 1500
        elif r == 2:
            reward = 700
        else:
            reward = 500
     
        print("You Win😊!")
        print("Congrats you won Rs.",reward)
        break

    
    elif b>a:
        print("your number is high")

    else:
        print("your number is low")

    if ch>0 and q!=0:
        x=int(input("""
If you want hint type 1:"""))


        if x==1:
            r=r+1
            hintques()
            print("NOTE:If you take another hint your prize money will decrease")
        elif x==0:
            q=0    

        else:
            c=0

else:
    print("You Lost😔")
    print("Number was",a)
