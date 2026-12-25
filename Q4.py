# 4. Write a program which accepts one number and prints that many numbers starting from 1.
# Input: 5
# Output: 12345



num = int(input("Enter a number: "))

for i in range(1, num + 1):
    print(i, end=" ")