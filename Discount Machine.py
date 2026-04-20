
# Discount Machine

price=int(input("enter the price of the product"))
discount=int(input("enter the discount alloted to you"))
damount=price*(discount/100)
fprice=price-damount
print(fprice)
if fprice>10000:
   print("Great Deal!")