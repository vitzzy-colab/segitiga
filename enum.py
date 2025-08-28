#Declare 
var = 100

#menampilkan output
print(f'nilai : {var}'*100)

print(1+2)
print(1-2)
print(1*2)
print(1/2)
print(1//2)
print(1%2)

#percabangan

a = 6
b = input("huruf : ")
#len = length
#barguna untuk mengukur panjang variable (string)
print(a+len(b))

#percabangan if else
if len(b) > 5:
    print(a)     
    if len(b) % 2 == 0:
        print(b*3)
    elif len(b) >= 10:
        print(b*2)
    else:
        print(b)

