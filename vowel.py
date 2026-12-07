sentence = input("Enter a sentence: ")

words = sentence.split()
count = 0

for word in words:
    if word[0] in "aeiouAEIOU":
        count += 1

print("Number of words starting with vowels:", count)
