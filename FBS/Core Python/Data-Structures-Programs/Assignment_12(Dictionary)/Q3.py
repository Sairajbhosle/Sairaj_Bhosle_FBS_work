# Python Program to Detect if Two Strings are Anagrams
str1=input('Enter String 1 :')
str2=input('Enter String 2 :')
r1=sorted(str1)
r2=sorted(str2)

if(r1==r2):
    print('Anagram')
else:
    print('Not Anagram')

