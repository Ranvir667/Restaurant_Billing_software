def calculate_bill(order, gst=True, discount=0):
    bill = {"items": [], "total": 0}

    subtotal = 0
    for item, details in order.items():
        price = details["price"] * details["qty"]
        subtotal += price
        bill["items"].append({"item": item, "qty": details["qty"], "price": price})

    gst_amt = (subtotal * 0.05) if gst else 0
    discount_amt = (subtotal * discount / 100)

    total = subtotal + gst_amt - discount_amt

    bill["subtotal"] = subtotal
    bill["gst"] = gst_amt
    bill["discount"] = discount_amt
    bill["total"] = total

    return bill, total
