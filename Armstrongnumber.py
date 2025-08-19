def check_armstrong_number(num):
  flag=num
  sum=0
  length=len(str(num))
  while num>0:
    rem=num%10
    sum=sum+rem**length
    num=num//10
  if flag==sum:
    return 'Armstrong number'
  else:
    return 'Not an Armstrong number '
inp_num=int(input('Enter a number :'))
result=check_armstrong_number(inp_num)
print(result)


def check_armstrong_number(n):
  length=len(n)
  total=0
  for digit in n:
     total=total+(int(digit)**length)

  if total == int(n):
      print("Armstrong Number")
  else:
      print("Not an Armstrong Number")
inp_n=(input())
check_armstrong_number(inp_n)

