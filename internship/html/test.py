def generate_bill(*arg):
   sum=0
   for i in str(arg):
    sum+=int(arg)
   print(f"subtotal{sum}")

generate_bill(1,2,3,4,5,6)
