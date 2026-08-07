# Import datetime module to print current date and time on bill
from datetime import datetime
# Take customer name as input
name = input("Enter Your Name: ")
print(name)
# Available list of items with prices
lists='''
Rice                    Rs 20/Kg
Sugar                   Rs 33/Kg
Salt                    Rs 15/Kg
Tea Powder              Rs 25/Each
Colgate                 Rs 10/Each
Tooth Brush             Rs 22/Each
Parchute Oil            Rs 42/Each
Clinic plus             Rs 1/Each
Chick shampooe          Rs 1/Each
MunchMax                Rs 10/Each
Dairy Milk              Rs 110/Each
Nivya Body Lotion       Rs 135/Each
Detol                   Rs 54/Each
Maggi                   Rs 15/Each
Freedom Oil             Rs 165/liter
Boost                   Rs 89/Each
Horlics                 Rs 56/Each
Notes                   Rs 25/Each
Pen                     Rs 5/Each
Pencil                  Rs 5/Each
Earser                  Rs 2/Each
Sharpener               Rs 4/Each
Pen pencil              Rs 15/Each
Water Bottle            Rs 20/liter
Cool drinks             Rs 55/liter
'''

#Initialize variables and lists to store item names, quantities, prices, and calculate total and final prices

price=0
pricelist=[]
totalprice=0
finalprice=0
ilist=[]
qlist=[]
plist=[]

#containing item names and their prices
items={
'Rice':20,
'Sugar':33,
'Salt':15,
'Tea Powder':25,
'Colgate':10,
'Tooth Brush':22,
'Parchute Oil':42,
'Clinic plus shampooe':1,
'Chick shampooe':1,
'MunchMax':10,
'Dairy Milk':110,
'Nivya Body Lotion':135,
'Detol':54,
'Maggi':15,
'Freedom Oil':165,
'Boost':89,
'Horlics':56,
'Notes':25,
'Pen':5,
'Pencil':5,
'Earser':2,
'Sharpener':4,
'Pen pencil':15,
'Water Bottle':20,
'Cool drinks':55
}
#if they want to display available items list enter 1
Option=int(input("for list of items enter 1: "))
if Option == 1:
    print(lists)
# Loop to allow multiple item purchases
for i in range(len(items)):
    # Ask user if they want to buy item or exit
    inp1=int(input("If you want to buy enter 1 or 2 exit: "))
    #Exit condition
    if inp1==2:
        break
    # If user wants to buy item
    if inp1==1:
        #Take item name from user
        item = input("Enter your items: ")
        #check if item is available in store
        if item in items.keys():
            #Take quantity item 
            quantity = int(input("Enter quantity: "))
            #caluclating price for item
            price = (quantity*(items[item]))
            # Store item details in lists
            pricelist.append((item,quantity,items,price))
            #total price of all items
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            #caluculating gst from total price
            gst = (totalprice*5)%100
            finalprice = totalprice + gst
        else:
            print("Item not found")
    else:
        print("you entered wrong number")
    #Ask user to bill the items 
    inp = input("Can I bill the items (yes/no): ")
    if inp.lower()=="yes":
        pass
        if finalprice!=0:
            print(25*("*"),"PATELS SUPERMARKET",("*")*25)
            print(60*" ","Manthani")
            print("Name:",name,50*"",datetime.now())
            print(70*"-")
            print(25*" ","Billing Started"," "*25)
            print(70*"-")
            #printing purchased items in alignment formate
            print(f"{'Sno':<5}{'Item':<20}{'Quantity':<10}{'Price':<10}")

            for i in range(len(pricelist)):
                print(f"{i+1:<5}{ilist[i]:<20}{qlist[i]:<10}{plist[i]:<10}")
            print("-"*70)
             # Print total price, GST, and final price
            print(f"{'Total Price':<35}{totalprice:<10}")
            print(f"{'GST (5%)':<35}{gst:<10.2f}")
            print("-"*70)
            print(f"{'Final Price':<35}{finalprice:<10.2f}")

            print("-"*70)


