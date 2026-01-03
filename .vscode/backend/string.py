s="Vishnu Wilson"
print(s.find("v"))
print(s.index("n"))
print(s.replace("wilson","kumar"))
a=",,Hello,World"
print(a.strip(','))      #strip is used to remove whitespace from the beginning and end of a string


#swapcase -->converts uppercase letters to lowercase and vice versa
print(s.swapcase())
print(s.startswith("V"))
print(s.partition(" "))
print(s.count("i"))
print(f"Length of the string is: {len(s)}")
b="Harsha vardhan" 
print(b.count("a"))
'''print(b[6]+b[0])
c=b.split()
print(c[0]+" "+c[1][::-1])'''
'''for i in range(len(b)):
    if i%2==0:
        print(b[i].capitalize(),end="")'''
'''c="Harsha vardhan"
for i in range(len(c)):
    print(c[i],end=" ")  '''
#1.incrementing each character by 1  
# 2.space by one letter
# 3.print ascii value of each character  
# 4.what is the differebce between single quate and double quote
'''for i in c:
    if i in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":
        print(chr(ord(i)+1),end="")
    if i in "abcdefghijklmnopqrstuvwxyz":
        print(chr(ord(i)+1),end="")   '''

age=12
print(f"My age is: {age}")
l="vishnu wilson"
print(" ".join(l))