
user = input("Enter Your Number: ") 
countuser = len(user)  

print(f"Unique Number (Length of input): {countuser}")

for digit in range(1, 10):
    count = user.count(str(digit))  
    print(f"Count of {digit}: {count}")
    





