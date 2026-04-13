#list and tuples
#6
##import random
##a=[0]*10
##
##for i  in range(10):
##    a[i]=random.randint(0,100)
##
##print(a)
##
##cem1=0
##say1=0
##cem2=0
##say2=0
##
##for i in range(10):
##    if a[i]<50:
##        cem1+=a[i]
##        say1+=1
##    else:
##        cem2+=a[i]
##        say2+=1
##
##if say1 !=0:
##    avg1=cem1/say1
##    print("50-den kicik ededlerin ededi ortasi:",avg1)
##else:
##    print("50-den kicik eded yoxdur")
##
##if say2 !=0:
##    avg2=cem2/say2
##    print("50-den boyuk ededlerin ededi ortasi:",avg2)
##else:
##    print("50-den boyuk eded yoxdur")

#7,8
##a=[0]*15
##for i in range(15):
##    a[i]=(i+1)**2
##
##print("ilk 5:", a[:5])
##print("son 5:", a[10:15])

#9
##def ortaq(list1,list2):
##    for i in range(len(list1)):
##        for j in range(len(list2)):
##            if list1[i]==list2[j]:
##                return True
##    return False
##        
##list1=[1,2,3]
##list2=[4,4,6]
##
##print(ortaq(list1,list2))

#10
##list1 = [11, 22, 33, 44, 55]
##list2 = [12, 23, 33, 45, 55]
##say=0
##for i in range(len(list1)):
##    if list1[i]==list2[i]:
##        print(list1[i],end=" ")
##        say+=1
##        
##print("say:",say)        

#11
##list1 = [3, 4, 6, 7, 23]
##list2=[0]*len(list1)
##for i in range(len(list1)):
##    list2[i-1]=list1[i]
##print(list2)

#12
##list1 = ['A', 'B', 'C']
##list2 = [1, 2, 3]
##yeni_list=[0]*len(list1)
##for i in range(len(list1)):
##    yeni_list[i]=[list1[i]]+[list2[i]]
##print(yeni_list)

#14
##import random
##n=int(input("list olcusu daxil et:"))
##a=[0]*n
##b=[]
##for i in range(n):
##    a[i]=random.randint(10,50)
##for i in range(n):
##    x=a[i]
##    k=1
##
##    while k**2<x:
##        k+=1
##
##    if k**2==x:
##        b+=[x]
##print(a,b)

#15
##import math
##import random
##n=int(input("list olcusu daxil et:"))
##a=[0]*n
##b=[]
##for i in range(n):
##    a[i]=random.randint(100,999)
##
##for i in range(n):
##    x=a[i]
##
##    r2=(x//10)%10
##    r3=x%10
##
##    if abs(r2-r3)%2==1 and (r2+r3)%2==1:
##        b+=[x]
##
##print(a,b)

#16
##import random
##n=int(input("list olcusu daxil et:"))
##a=[0]*n
##b=[]
##for i in range(n):
##    a[i]=random.randint(0,100)
##
##for i in range(n):
##    x=a[i]
##    if x>1:
##        t=True
##
##        for j in range(2,x):
##            if x%j==0:
##                t=False
##                break
##        if t:
##            b+=[x]
##
##print(a,b)

#17
##import random
##n=int(input("list olcusu daxil et:"))
##a=[0]*n
##b=[]
##for i in range(n):
##    a[i]=random.randint(-10,10)
##
##for i in range(n):
##    x=a[i]
##    if x<0 or x%2==0:
##        b+=[x]
##
##print(a,b)

#19
##a=int(input("ededi daxil edin:"))
##b=[]
##for i in range(1,a+1):
##    if a%i==0:
##        b+=[i]
##print(b)

#22
##import random
##n=int(input("list olcusu daxil et:"))
##a=[0]*n
##b=[]
##say=0
##for i in range(n):
##    a[i]=random.randint(-100,100)
##
##for i in range(n):
##    if a[i]>0:
##        b+=[a[i]]
##        say+=1
##
##for i in range(n):
##    if a[i]<0:
##        b+=[a[i]]
##
##
##print(a,b)
##print("say:",say)

#26
##a = list(map(int, input("Massivi daxil et: ")))
##
##maks = a[0]
##say = 1
##
##for i in range(1, len(a)):
##    if a[i] > maks:
##        maks = a[i]
##        say = 1
##    elif a[i] == maks:
##        say += 1
##
##print("max:", maks)
##print("say:", say)

#27
##a = list(map(int, input("Massivi daxil et: ")))
##
##n = len(a)
##h = n // 2
##
##for i in range(h // 2):
##    a[i], a[h - 1 - i] = a[h - 1 - i], a[i]
##
##for i in range(h // 2):
##    a[h + i], a[n - 1 - i] = a[n - 1 - i], a[h + i]
##
##print(a)

#29
##fizika = int(input())
##riyaziyyat = int(input())
##kimya = int(input())
##ingilis = int(input())
##ana_dili = int(input())
##
##qiymetler = [fizika, riyaziyyat, kimya, ingilis, ana_dili]
##
##A = 0
##B = 0
##C = 0
##D = 0
##E = 0
##
##i = 0
##while i < 5:
##    x = qiymetler[i]
##
##    if x >= 91 and x <= 100:
##        A = A + 1
##    elif x >= 81 and x <= 90:
##        B = B + 1
##    elif x >= 71 and x <= 80:
##        C = C + 1
##    elif x >= 61 and x <= 70:
##        D = D + 1
##    else:
##        E = E + 1
##
##    i = i + 1
##
##print("A:", A)
##print("B:", B)
##print("C:", C)
##print("D:", D)
##print("E:", E)

#30
##answers = []
##
##for i in range(5):
##    cavab = input()
##    answers = answers + [cavab]
##
##he_sayi = 0
##for cavab in answers:
##    if cavab == "hə":
##        he_sayi += 1
##
##if he_sayi >= 4:
##    mesaj = "elaci"
##elif he_sayi == 3:
##    mesaj = "yaxshi"
##elif he_sayi == 2:
##    mesaj = "kafi"
##else:
##    mesaj = "pis"
##
##print("netice:", mesaj)














