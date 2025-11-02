#mashin hesab 5 kareh ba if
result=0
a=float(input('please enter a number 1:'))
b=float(input('please enter a number 2:'))
x=input('please enter a charcter:')
if x[0] in ('a','A','+'):#Add ==>in 
    print(a,'+',b,'=',a+b)
elif x[0] in ('s','S','-'):#Sub
    print(a,'-',b,'=',a-b)
elif x[0] in ('d','D','/'):#Div
    print(a,'/',b,'=',a/b)
elif x[0] in ('M','m','*'):#Mul
    print(a,'*',b,'=',a*b)
elif x[0] in ('h','H','%'):#Mod
    print(a,'%',b,'=',a%b)
else:
    print('invalid char')
