#نمايش تعداد ارقام
#روش اول
x=input('lotfan 1 adad vared konid:')
print('Number of digits=',len(x))
#روش دوم
x=int(input('please enter a number:'))#123
c=0#تعداد ارقام
while x>0:#True True True False
    d=x%10 #3 2 1
    x=x//10#12 1 0
    c=c+1#3
print('Numbder of digits=',c)#3
