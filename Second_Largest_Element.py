arr=[1,10,8,9,6]
max=float('-inf')
sec=float('-inf')
for i in arr:
  if(i>max):
    sec=max
    max=i
  elif(i<max and i>sec):
    sec=i;
print(sec)
