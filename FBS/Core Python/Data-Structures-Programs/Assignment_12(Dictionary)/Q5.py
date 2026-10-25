# 5. Python Program to Count the Number of Vowels in a String
def vowel(str):
    count=0
    for ele in str:
        if(ele=='a' or ele=='e' or ele=='i' or ele=='o' or ele=='u'):
            count+=1
    print(count)


str=input('Enter String :')
vowel(str)
