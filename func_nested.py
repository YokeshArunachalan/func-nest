# Nested function 
 
def outer():
  def inner():
    print("nested function: inner")
  inner()
  print("nested function: outer")
outer()

# LAMBDA FUNCTION

square=lambda a:a*a
print(square(5))

square=lambda a,b:a+b
print(square(30,10))

def mul(n):
    return lambda x:n*x
ans=mul(5)
print(ans(10))

#LIST FUNCTION
 
veg=input("Enter the vegetables names: ").split()
print(veg)

veg.insert(1,"brinjal")
print (veg)
 
veg.append("cauliflower")
print(veg)
 
veg.remove("onion")
print(veg)

veg.pop(2)
print(veg)

veg.clear()
print(veg)

#TUPLE FUNCTION 

tup=("mango","apple")
print(tup)

list_tup=tuple(input("Enter the vehicles: ").split())
print(list_tup)

lists=list(list_tup)
print(list_tup)

lists.insert(0,"car")
print(lists)



