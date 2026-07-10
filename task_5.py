sales_data = [
    {"product": "Смартфон","category": "Електроніка","quantity": 1,"price": 15000},
    {"product": "Книга 'Python для всіх'","category":"Книги","quantity": 2,"price": 700},
    {"product": "Морозиво","category": "Солодощі","quantity": 4,"price": 75},
    {"product": "Навушники","category": "Електроніка","quantity": 2,"price": 2500},
    {"product": "Чайник","category": "Побутова техніка","quantity": 1,"price": 1200},
    {"product": "Зефір","category": "Солодощі","quantity": 1,"price": 350},
    {"product": "Книга 'Алгоритми'","category": "Книги","quantity": 1,"price": 900},
    {"product": "Ноутбук","category": "Електроніка","quantity": 1,"price": 32000}
]
category_report = {}

for sale in sales_data:
    category_sale = sale["category"]
    if category_sale not in category_report:
        category_report[category_sale] = {
            "total_revenue": 0,
            "total_items_sold": 0,
            "items_sold":[]
        }
    category_report[category_sale]["total_revenue"] += sale["quantity"] * sale["price"]
    category_report[category_sale]["total_items_sold"] += sale["quantity"]
    category_report[category_sale]["items_sold"].append(sale["product"])


print(category_report)

