import tkinter as tk
from tkinter import messagebox
import re
import json
from urllib import request
from urllib.error import HTTPError, URLError

# Create the desktop window
root = tk.Tk()
root.title("Purchase Entry Form")
root.geometry("400x450")

# Product ID
tk.Label(root, text="Product ID").pack()
product_id = tk.Entry(root)
product_id.pack()

# Product Description
tk.Label(root, text="Product Description").pack()
description = tk.Entry(root)
description.pack()

# Customer Name
tk.Label(root, text="Customer Name").pack()
customer_name = tk.Entry(root)
customer_name.pack()

# Customer Email
tk.Label(root, text="Customer Email").pack()
customer_email = tk.Entry(root)
customer_email.pack()

# Price
tk.Label(root, text="Price ($)").pack()
price = tk.Entry(root)
price.pack()

# Online or in-store checkbox
online = tk.BooleanVar()
tk.Checkbutton(root, text="Online Purchase", variable=online).pack()


def submit_purchase():
    # Package purchase information into a JSON payload
    # Validate price
    try:
        purchase_price = float(price.get())

        if not 0 <= purchase_price <= 1000:
            messagebox.showerror("Error", "Price must be between $0 and $1,000.")
            return

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid price.")
        return
    payload = {
        "product_id": product_id.get(),
        "description": description.get(),
        "customer_name": customer_name.get(),
        "customer_email": customer_email.get(),
        "price": purchase_price,
        "online": online.get(),
    }

    # Send JSON payload to Flask API
    try:
        data = json.dumps(payload).encode("utf-8")
        api_request = request.Request(
            "http://127.0.0.1:5000/purchase",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with request.urlopen(api_request, timeout=10) as response:
            if response.status == 201:
                messagebox.showinfo("Success", "Purchase submitted successfully!")
            else:
                messagebox.showerror("Error", response.read().decode("utf-8"))

    except HTTPError as exc:
        messagebox.showerror("Error", exc.read().decode("utf-8"))
    except URLError as exc:
        messagebox.showerror("Connection Error", f"Unable to connect to API: {exc}")


# Submit button
tk.Button(root, text="Submit Purchase", command=submit_purchase).pack(pady=15)

# Keep the window open
root.mainloop()
