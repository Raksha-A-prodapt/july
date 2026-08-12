def revenue(data):
    total_revenue = 0
    for item in data:
        total_revenue += item['unit_price'] * item['stock_qty']
    return total_revenue