# 01 Reverse a String Without Slicing
# Given a string, print its characters in reverse order. Use a loop; do not use slicing or built-in reverse helpers. Preserve spaces and letter case.
'''str = input("Enter a string: ")
rev = " "
for i in range(len(str) -1, -1, -1):
    rev += str[i]
print(rev)'''

# 02 Check Whether a String Is a Palindrome
# Given a string, determine whether it reads the same forwards and backwards. Ignore letter case and spaces; keep punctuation as significant characters.
'''str = input("Enter a string: ")
str = str.replace(" ", "")
str = str.lower()
rev = ""
for i in range(len(str) -1, -1, -1):
    rev += str[i]
if str == rev:
    print("Palindrome")
else:
    print("Not Palindrome")'''

# 03 Count Vowels and Consonants
# Count vowels (a, e, i, o, u) and consonants in a given string. Count alphabetic characters only; ignore digits, spaces, and punctuation. Treat uppercase and lowercase equally.
'''str = input("Enter a string: ")
str = str.lower()
vowels_count = 0
consonants_count = 0
vowel = "aeiou"
for ch in str:
    if ch.isalpha():
        if ch in vowel:
            vowels_count += 1
        elif ch not in vowel:
            consonants_count += 1
print("Vowels:", vowels_count)  
print("Consonants:", consonants_count)'''

# 04 Character Frequency
# Print the frequency of every character in the input string, in order of its first appearance. Treat uppercase and lowercase as different; include spaces. Use a dictionary.
'''str = input("Enter a string: ")
d = {}
count = 0
for ch in str:
    if ch in d:
        d[ch] += 1
    else:
        d[ch] = 1
for key, value in d.items():
    print(key, ":", value)'''

# 05 First Non-Repeating Character
# Find the first character that appears exactly once in a string. Search from left to right; treat uppercase and lowercase as different and include spaces. If none exists, print None.
'''str = input("Enter a string: ")
d = {}
for ch in str:
    if ch in d:
        d[ch] += 1
    else:
        d[ch] = 1
for ch in str:
    if d[ch] == 1:
        print(ch)
        break
else:
    print(None)'''
