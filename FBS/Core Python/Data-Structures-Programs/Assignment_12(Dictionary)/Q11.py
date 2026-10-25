# 11. Python Program to Take in a String and Replace Every Blank Space
# with Hyphen
def blank(str):
    s=str.replace(' ','#')
    print(s)
str='Python is Platform independent'
blank(str)