#mashin hesab 5 kareh ba if
result=0
a=float(input('please enter a number 1:'))
b=float(input('please enter a number 2:'))
x=input('please enter a charcter:')
if x[0] in ('a','A','+'):#Add ==>in 
    result=a+b
elif x[0] in ('s','S','-'):#Sub
    result=a-b
elif x[0] in ('d','D','/'):#Div
    result=a/b
elif x[0] in ('M','m','*'):#Mul
    result=a*b
elif x[0] in ('h','H','%'):#Mod
    result=a%b
else:
    print('invalid char')
print(a,x,b,'=',result)


