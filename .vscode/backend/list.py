car=["BMW","Audi","Toyota","Mercedes"]
num=['b1','b2','b3','b4']
for i in range(len(car)):
    for j in range(len(num)):
        if i==j:
            print(car[i],num[j])
'''for i,j in zip(car,num):
    print(i,j) '''


a=('apple','banana','cherry')
b=(1,2,3,4)
for i in range(len(a)):
    for j in range(len(b)):
        if i==j:
            print(a[i],b[j])
c={1,2,3,4}
d={'a','b','d','d'} #slcing not possible in set
for i,j in zip(c,d):  #set does not support indexing :
    print(i,j)

e={1:'apple',2:'banana',3:'cherry'}
for i in e.items():
    print(i)