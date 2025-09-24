a = int(input("a:"))
b = int(input("b:"))
c = int(input("c:"))

if a>b: #ak je A vačšia takto vytera postupnost usporiadania
    if c>a:
        print(c,a,b)
    if c>b:
        print (a,c,b)
    if c<b:
        print(a,b,c)
if b>a: #ak je B vacšie
    if c>b:
        print(c,b,a)
    if  (c<b) and (c>a):
        print(b,c,a)
    if a>c:
        print(b,a,c)
