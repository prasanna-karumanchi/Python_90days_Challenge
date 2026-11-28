# 01 Remove Duplicate Characters
# Keep only the first occurrence of each character, preserving the original order. Treat case and spaces as significant.
'''str = input("Enter a string: ")
result = ""
for ch in str:
    if ch in result:
        continue
    else:
        result += ch
print(result)'''

# 02 Check Anagrams
# Determine whether two strings contain exactly the same characters with the same counts. Ignore case and spaces; keep punctuation significant.
'''str1 = input("Enter a string: ")
str2 = input("Enter a string: ")
str1 = str1.lower()
str2 = str2.lower()
str1 = str1.replace(" ", "")
str2 = str2.replace(" ", "")
str1 = sorted(str1)
str2 = sorted(str2)
if str1 == str2:
    print("Anagram")
else:
    print("Not Anagram")'''

# 03 Reverse Words in a Sentence
# Reverse the order of words, not the characters inside each word. Treat whitespace as a separator and join words with a single space.
'''s = input("Enter a sentence: ")
words = s.split()
rev = words[::-1]
rev = " ".join(rev)
print(rev)'''

# 04 Most Frequent Character
# Find the character with the highest frequency. Ignore spaces, preserve case, and break ties by first appearance. Print None if no character remains.
'''str = input("Enter a string: ")
s = str.replace(" ", "")
d = {}
for ch in s:
    if ch in d:
        d[ch] += 1
    else:
        d[ch] = 1
if d:
    highest_freq = max(d.values())
    for ch in s:
        if d[ch] == highest_freq:
            print(ch, ":", d[ch])
            break
else:
    print("None")'''

# 05 String Compression
# Replace each consecutive run of identical characters with the character followed by its count, including runs of length one. Input contains English letters only; case matters.
'''s = input("Enter a string: ")
result = ""
count = 1
for i in range(len(s)):
    if i < len(s) - 1 and s[i] == s[i + 1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1
print(result)'''