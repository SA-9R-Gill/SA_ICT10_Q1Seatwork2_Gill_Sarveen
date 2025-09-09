from pyscript import display
# Restaurant Order System using Python Data Types


# String data type
restaurant_name = "Sardines diner"
owner_nameme = "Sarveen"


# Integer data type
year_since = 2025


# Float data type
tax_rate = 0.5  # 50% tax rate


# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = False


# List data type
product_names = ["Spaghetti Carbonara", "Garlic Bread", "Caesar Salad","Capresse Salad", "Gelato","Tortelli and Ravioli","Tiramisù"]
beverages = ["Iced Tea", "Sparkling Water", "Soda"]


# Tuple data type
business_hours = ("11:00 AM", "10:00 PM")


# Dictionary data type
menu = {
    "Spaghetti Carbonara": 79.99,
    "Caesar Salad": 150.00,
    "Garlic Bread": 50.00,
    "Iced Tea": 30.00,
    "Sparkling Water": 20.00,
    "Capresse Salad": 120.00,
    "Gelato": 60.00,
    "Tortelli and Ravioli": 200.00,
    "Tiramisù": 90.00,
    "Soda": 25.00
}


# Set data type
common_allergens = {"gluten", "dairy", "nuts"}


# Displaying restaurant information
display(restaurant_name, target="Name")
display(f"Owner: {owner_nameme}", target="owner")
display(f"Since {year_since}", target="year")
display(f"Menu Pricelist", target="_title")


# Display menu items
display(product_names[0], target="prd1")
display(f"₱{menu['Spaghetti Carbonara']:.2f}", target="p1")

display(product_names[1], target="prd2")
display(f"₱{menu['Garlic Bread']:.2f}", target="p2")

display(product_names[2], target="prd3")
display(f"₱{menu['Caesar Salad']:.2f}", target="p3")

display(product_names[3], target="prd6")
display(f"₱{menu['Capresse Salad']:.2f}", target="p6")

# Desserts
display(product_names[4], target="prd7")
display(f"₱{menu['Gelato']:.2f}", target="p7")

display(product_names[5], target="prd8")
display(f"₱{menu['Tortelli and Ravioli']:.2f}", target="p8")

display(product_names[6], target="prd9")
display(f"₱{menu['Tiramisù']:.2f}", target="p9")

# Beverages
display(beverages[0], target="prd4")
display(f"₱{menu['Iced Tea']:.2f}", target="p4")

display(beverages[1], target="prd5")
display(f"₱{menu['Sparkling Water']:.2f}", target="p5")

display(beverages[2], target="prd10")
display(f"₱{menu['Soda']:.2f}", target="p10")


# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")




# Display order type
display(f"Dine-in Available", target="orderType")
