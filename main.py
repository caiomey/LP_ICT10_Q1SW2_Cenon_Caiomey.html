from pyscript import display
#Restaurant Ordering System using Python Data Types


#String Data Type
restaurant_name = "Twirl and Toss"
owner_name = "Caiomey Cenon"


#Integer Data Type
year_since = 2025


#Float Data Type
tax_rate = 0.08


#Boolean Data Type
has_delivery = True
is_dine_in = True
is_takeaway = False


#List Data Types
product_names = ["Truffle Pasta", "Mushroom Soup", "Salmon Bagel"]
beverages = ["Sparkling Water", "Lemonade"]


#Tuple Data Types
business_hours = ("10:00AM", "10:00PM")


#Dictionary Data Types
menu = {
   "Truffle Pasta": 150.00,
   "Mushroom Soup": 100.00,
   "Salmon Bagel": 100.00,
   "Sparkling Water": 30.00,
   "Lemonade": 30.00
}


#Set Data Types
common_allergens = {"nuts", "dairy", "gluten"}


#Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")


#Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Truffle Pasta']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu['Mushroom Soup']:.2f}", target="price2")
display(product_names[2], target="prod3")
display(f"₱{menu['Salmon Bagel']:.2f}", target="price3")
display(beverages[0], target="prod4")
display(f"₱{menu['Sparkling Water']:.2f}", target="price4")
display(beverages[0], target="prod5")
display(f"₱{menu['Lemonade']:.2f}", target="price5")


#Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


#Display order type
display(f"Dine-in Available", target="orderType")