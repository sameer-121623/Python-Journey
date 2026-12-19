a="Some people arrive like a quiet season, and suddenly every ordinary day feels new."
print(a)

for d in a:        #we can use a for loop for string 
    print(d);

print(len(a))   #its shows the length or count of the letter in string output is 82

#its checks wheather the matching word is present in a string or not
print("like" in a)  
print("soon" in a)

print("like" not in a)  
print("soon" not in a)

#slice 
print(a[2:5])  #two is a starting position and 5 is ending but it not include 5 you can say 5 is a ending point

#uppercase
print(a.upper())

#lowercase
print(a.lower())

#capitalize its make a first letter of first word in uppercase
print(a.capitalize())

#strips its removes the whitespacing in a string
print(a.strip())

#replace is used to replace a word or a letter from a string 
print(a.replace("a","b"))

#concatetion used to combine two string 
b="Sameer"
c="Gupta"
print(b+c)
print(b+" "+c)

#string formatting is used to add a variable into a string 
d=f"i am Sameer {c}"
print(d)

#sometimes there is some speacial character is used in a string but we can not used it directly so we used a escape character method is used eg \\
print("sameer is a boy \" and \"he likes to play a games")   #here we have used a double quotes in a string 
