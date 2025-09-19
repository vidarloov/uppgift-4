import csv
import os
import locale

def format_currency(value):
    return locale.currency(value,grouping=True)

def load_data(filename): 
    products = []
    
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            id = int(row['id'])
            name = row['name']
            desc = row['desc']
            price = float(row['price'])
            quantity = int(row['quantity'])
            
            products.append(
                {                   
                    "id": id,       
                    "name": name,
                    "desc": desc,
                    "price": price,
                    "quantity": quantity
                }
            )
    
    return products

   
def view_product(asked_id, products):
    for product in products:
        if product['id'] == asked_id - 1:
            return product
    else:
        print("produkten hittades inte")

def remove_product(remove_id, products):
    for i, product in enumerate(products):
        if product["id"] == remove_id - 1:
            removed = products.pop(i)
            return removed

def add_product(new_name, new_desc, new_price, new_quantity, products):
    products.append(
        {
            "name": new_name,
            "desc": new_desc,
            "price": new_price,
            "quantity": new_quantity
        }
    )
    return products

def update_product(update_id, new_name, new_desc, new_price, new_quantity, products):
    for product in products:
        if product["id"] == update_id:
            product["name"] = new_name
            product["desc"] = new_desc
            product["price"] = new_price
            product["quantity"] = new_quantity
            return product


os.system('cls')
locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  


products = load_data('db_products.csv')
asked_id = int(input("Ange ett ID att söka efter"))
prod = view_product(asked_id, products)
print(prod)


svar = input("Vill du lägga till en produkt? (j/n)")
if svar.lower() == "j":
    new_name = input("Ange ett namn")
    new_desc = input("Ange en beskrivning")
    new_price = int(input("Ange vilket pris du vill ha"))
    new_quantity = int(input("Ange hur många du vill lägga till"))
    add_product(new_name, new_desc, new_price, new_quantity, products)

svar = input("Vill du ändra en produkt? (j/n) ")
if svar.lower() == "j":
    update_id = int(input("Ange ID för produkten du vill ändra: "))
    new_name = input("Ange ett nytt namn: ")
    new_desc = input("Ange en ny beskrivning: ")
    new_price = float(input("Ange ett nytt pris: "))
    new_quantity = int(input("Ange ett nytt antal: "))

    updated = update_product(update_id, new_name, new_desc, new_price, new_quantity, products)

svar = input("Vill du ta bort en produkt? (j/n) ")
if svar.lower() == "j":
    asked_id = int(input("Ange ett ID att ta bort"))
    removed = remove_product(asked_id, products)
    print(removed)

for idx, product in enumerate(products, 1):
    print(f"{idx} {product['name']} {product['price']}")