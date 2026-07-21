import customtkinter as ctk
from tkinter import messagebox
from api import get_exchange_rates
from datetime import datetime

# ---------------- Appearance ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- Window ----------------

app = ctk.CTk()
app.title("Currency Converter")
app.geometry("900x650")
app.resizable(False, False)

# ---------------- Data ----------------

currencies = [
    "USD",
    "EUR",
    "GBP",
    "INR",
    "JPY",
    "AUD",
    "CAD",
    "CHF",
    "CNY",
    "SGD"
]

history = []

# ---------------- Functions ----------------

def show_history():
    history_box.configure(state="normal")
    history_box.delete("1.0", "end")

    if len(history) == 0:
        history_box.insert("end", "No conversions yet.")
    else:
        for item in reversed(history[-10:]):
            history_box.insert("end", item + "\n")

    history_box.configure(state="disabled")


def swap_currency():
    a = from_menu.get()
    b = to_menu.get()

    from_menu.set(b)
    to_menu.set(a)


def convert():

    try:
        amount = float(amount_entry.get())
    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid amount."
        )
        return

    from_currency = from_menu.get()
    to_currency = to_menu.get()

    rates = get_exchange_rates(from_currency)

    if rates is None:
        status_label.configure(
            text="Offline",
            text_color="red"
        )

        messagebox.showerror(
            "Network Error",
            "Unable to fetch exchange rates."
        )
        return

    status_label.configure(
        text="Connected",
        text_color="lightgreen"
    )

    if to_currency not in rates:

        messagebox.showerror(
            "Unsupported",
            "Currency not found."
        )
        return

    converted = amount * rates[to_currency]

    rate = rates[to_currency]

    result_label.configure(
        text=f"{amount:.2f} {from_currency}\n\n↓\n\n{converted:.2f} {to_currency}"
    )

    rate_label.configure(
        text=f"1 {from_currency} = {rate:.4f} {to_currency}"
    )

    update_label.configure(
        text="Last Updated : "
        + datetime.now().strftime("%d %b %Y  %H:%M:%S")
    )

    history.append(
        f"{amount:.2f} {from_currency}  →  {converted:.2f} {to_currency}"
    )

    show_history()

    # ---------------- Header ----------------

header = ctk.CTkFrame(
    app,
    corner_radius=15,
    height=70
)
header.pack(fill="x", padx=20, pady=(20, 10))

title = ctk.CTkLabel(
    header,
    text="💱 Currency Converter",
    font=("Segoe UI", 28, "bold")
)
title.pack(pady=15)

# ---------------- Main Card ----------------

main_card = ctk.CTkFrame(
    app,
    corner_radius=15
)
main_card.pack(fill="x", padx=20, pady=10)

# Amount

amount_label = ctk.CTkLabel(
    main_card,
    text="Amount",
    font=("Segoe UI", 16)
)
amount_label.grid(
    row=0,
    column=0,
    columnspan=2,
    pady=(20, 5)
)

amount_entry = ctk.CTkEntry(
    main_card,
    width=320,
    height=40,
    placeholder_text="Enter Amount"
)
amount_entry.grid(
    row=1,
    column=0,
    columnspan=2,
    pady=(0, 20)
)

# From

from_label = ctk.CTkLabel(
    main_card,
    text="From Currency"
)
from_label.grid(
    row=2,
    column=0,
    padx=20,
    pady=5
)

# To

to_label = ctk.CTkLabel(
    main_card,
    text="To Currency"
)
to_label.grid(
    row=2,
    column=1,
    padx=20,
    pady=5
)

from_menu = ctk.CTkOptionMenu(
    main_card,
    values=currencies,
    width=180
)
from_menu.set("USD")

from_menu.grid(
    row=3,
    column=0,
    padx=20,
    pady=10
)

to_menu = ctk.CTkOptionMenu(
    main_card,
    values=currencies,
    width=180
)
to_menu.set("INR")

to_menu.grid(
    row=3,
    column=1,
    padx=20,
    pady=10
)

# Buttons

swap_button = ctk.CTkButton(
    main_card,
    text="Swap",
    width=170,
    command=swap_currency
)

swap_button.grid(
    row=4,
    column=0,
    padx=20,
    pady=20
)

convert_button = ctk.CTkButton(
    main_card,
    text="Convert",
    width=170,
    command=convert
)

convert_button.grid(
    row=4,
    column=1,
    padx=20,
    pady=20
)

# ---------------- Result Card ----------------

result_frame = ctk.CTkFrame(
    app,
    corner_radius=15
)
result_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

result_title = ctk.CTkLabel(
    result_frame,
    text="Conversion Result",
    font=("Segoe UI", 18, "bold")
)
result_title.pack(pady=(15, 5))

result_label = ctk.CTkLabel(
    result_frame,
    text="Enter an amount and click Convert",
    font=("Segoe UI", 20, "bold"),
    justify="center"
)
result_label.pack(pady=10)

rate_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Segoe UI", 14)
)
rate_label.pack()

update_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Segoe UI", 12)
)
update_label.pack(pady=(5, 15))


# ---------------- Bottom Section ----------------

bottom_frame = ctk.CTkFrame(
    app,
    corner_radius=15
)
bottom_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

# History

history_title = ctk.CTkLabel(
    bottom_frame,
    text="Recent Conversions",
    font=("Segoe UI", 18, "bold")
)

history_title.pack(pady=(15, 10))

history_box = ctk.CTkTextbox(
    bottom_frame,
    width=800,
    height=120
)

history_box.pack(
    padx=15,
    pady=(0, 15),
    fill="both",
    expand=True
)

history_box.insert("1.0", "No conversions yet.")
history_box.configure(state="disabled")


# ---------------- Status Bar ----------------

status_frame = ctk.CTkFrame(
    app,
    height=40,
    corner_radius=10
)

status_frame.pack(
    fill="x",
    padx=20,
    pady=(0, 10)
)

status_label = ctk.CTkLabel(
    status_frame,
    text="Ready",
    text_color="lightgreen",
    font=("Segoe UI", 13)
)

status_label.pack(
    side="left",
    padx=15,
    pady=10
)

footer = ctk.CTkLabel(
    status_frame,
    text="Powered by ExchangeRate API",
    font=("Segoe UI", 12)
)

footer.pack(
    side="right",
    padx=15
)
# ---------------- Initial State ----------------

from_menu.set("USD")
to_menu.set("INR")

amount_entry.focus()

# Configure grid columns
main_card.grid_columnconfigure(0, weight=1)
main_card.grid_columnconfigure(1, weight=1)

# ---------------- Start Application ----------------

app.mainloop()