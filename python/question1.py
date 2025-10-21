import datetime
salary=int(input("enter your salary -"))
incentive=int(input("enter your incentive -"))
z=salary+incentive #total salary
budget=z*0.4
today = datetime.date.today()
formatted_date = today.strftime("%d")
arr=[{
    "Category":"food",
    "Amount":0.3*budget,
    "date":formatted_date

},{
   "Category":"rent",
    "Amount":0.2*budget,
    "date":formatted_date 
},{
    "Category":"entertiament",
    "Amount":0.4*budget,
    "date":formatted_date 
}]

for i in arr:
    if i["Amount"]>budget:
        print(f"{i['Category']} is overbudget")
    elif i["Amount"]==budget:
        print(f"{i['Category']} is on track ")
    else:
        print(f"{i['Category']} is uderbudget")    



