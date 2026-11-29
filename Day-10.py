# 01 Find the Longest Word
# Given a sentence of English words separated by whitespace, print the longest word. If tied, choose the first. Print None for an empty or whitespace-only sentence.
'''s = input("Enter a sentence: ")
words = s.split()
if words:
    longest_word = words[0]
    for i in range(len(words)):
        if len(longest_word) < len(words[i]):
            longest_word = words[i]
    print(longest_word)
else:
    print("None")'''

# 02 Check Pangram
# Determine whether a sentence contains every English letter from a to z at least once. Ignore case and non-letter characters. Print Yes or No.
'''s = input("Enter a sentence: ")
s = s.lower()
if s:
    letters = "abcdefghijklmnopqrstuvwxyz"
    for i in letters:
        if i not in s:
            print("No")
            break
    else:
        print("Yes")
else:
    print("No")'''

# 03 Find All Substrings
# Print all non-empty contiguous substrings in order of starting index, then increasing length. Include duplicates; separate outputs with commas. For empty input print None.
'''s = input("Enter a string: ")
if s:
    sub_str = []
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub_str.append(s[i : j])
    print(", ".join(sub_str))
else:
    print("None")'''

# 04 Longest Common Prefix
# Given a non-empty list of strings, print the longest prefix shared by every string. Case matters. Print None if there is no common prefix.
'''str = input("Enter strings: ")
words = [word.strip() for word in str.split(",")]
prefix = words[0]
for word in words[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]
if prefix == "":
    print(None)
else:
    print(prefix)'''

# 05 Longest Substring Without Repeating Characters
# Given a string, print its longest contiguous substring containing no repeated characters. Case and spaces matter. Break ties by earliest starting index. Print None for empty input.
'''str = input("Enter a string: ")
long_substr = ""
for i in range(len(str)):
    current_substr = ""
    for j in range(i, len(str)):
        if str[j] in current_substr:
            break
        else:
            current_substr += str[j]
    if len(current_substr) > len(long_substr):
        long_substr = current_substr
if long_substr == "":
    print(None)
else:
    print(long_substr)'''
