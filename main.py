#Write a program to check alphabet “A” is present in the given string or not. And terminate the loop after finding the alphabet “A.”

word=input("Enter a word to check: ")

for i in word:
    if i == 'A':
        print("Found A")
        break
    else:
       print(i)