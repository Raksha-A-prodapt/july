import csv
import json
def writeData():
    invent= [
    {"sku": "SKU-1001", "name": "Wireless Mouse", "unit_price": 19.99, "stock_qty": 50, "category": "Electronics"},
    {"sku": "SKU-1002", "name": "Bluetooth Speaker", "unit_price": 45.50, "stock_qty": 8, "category": "Electronics"},
    {"sku": "SKU-2001", "name": "Notebook Pack", "unit_price": 5.25, "stock_qty": 200, "category": "Stationery"}
]
    with open("inventory.json", "w") as f:
        json.dump(invent, f)

    sales_rows = [
        {"sku": "SKU-1001", "qty_sold": "5", "discount_pct": "10", "channel": "online"},
        {"sku": "SKU-1002", "qty_sold": "10", "discount_pct": "0", "channel": "in-store"},   # oversold: stock is 8
        {"sku": "SKU-2001", "qty_sold": "20", "discount_pct": "5", "channel": "online"},
    {"sku": "SKU-9999", "qty_sold": "3", "discount_pct": "0", "channel": "online"},        # unknown SKU
    {"sku": "", "qty_sold": "4", "discount_pct": "0", "channel": "in-store"},                # malformed: missing sku
]
    with open("sales.csv", "w") as f:
     writer=csv.DictWriter(f, fieldnames=["sku", "qty_sold", "discount_pct", "channel"])
     writer.writeheader()
     writer.writerows(sales_rows)
writeDatahttps://labs.kanonkode.com/dashboard?r=mx1uh8rl
()