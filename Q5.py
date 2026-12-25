# 5. Write a program which accepts one number and prints that many numbers in reverse
# order.
# Input: 5
# Output: 54321


num = int(input("Enter a number: "))

for i in range(num, 0, -1):
    print(i, end=" ")