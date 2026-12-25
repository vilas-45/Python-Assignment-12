# 1. Write a program which accepts one character and checks whether it is vowel or consonant.
# Input: a
# Output: Vowel

ch = input("Enter a character: ")

if ch in 'aeiouAEIOU':
    print("Vowel")
else:
    print("Consonant")