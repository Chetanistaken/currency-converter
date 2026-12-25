"""CustomTkinter desktop app for live currency conversion."""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal, InvalidOperation
from queue import Empty, SimpleQueue
from tkinter import messagebox
import customtkinter as ctk
from api import ExchangeRateError, fetched_at_utc, get_exchange_rates

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
CURRENCIES = ["USD", "EUR", "GBP", "INR", "JPY", "AUD", "CAD", "CHF", "CNY", "SGD", "NZD", "HKD", "KRW", "THB", "MYR", "IDR", "PHP", "VND", "AED", "SAR", "ZAR", "BRL", "MXN", "ARS", "TRY", "ILS", "PLN", "SEK", "NOK", "DKK", "ISK", "CZK", "HUF", "RON", "BGN", "UAH", "EGP", "NGN", "KES", "GHS", "MAD", "PKR", "BDT", "LKR", "NPR"]

class CurrencyConverter(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Currency Converter")
        self.geometry("760x700")
        self.minsize(560, 620)
        self.executor = ThreadPoolExecutor(max_workers=2, thread_name_prefix="rates")
        self.completed: SimpleQueue = SimpleQueue()
        self.closing = False
        self.history: list[str] = []
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        header = ctk.CTkFrame(self, corner_radius=16)
        header.grid(row=0, column=0, padx=22, pady=(22, 12), sticky="ew")
        ctk.CTkLabel(header, text="💱  Currency Converter", font=("Segoe UI", 27, "bold")).pack(pady=(17, 4))
        ctk.CTkLabel(header, text="Quick exchange estimates with live rates", text_color="#9CA3AF").pack(pady=(0, 17))

        card = ctk.CTkFrame(self, corner_radius=16)
        card.grid(row=1, column=0, padx=22, pady=8, sticky="ew")
        card.grid_columnconfigure((0, 1, 2), weight=1)
        ctk.CTkLabel(card, text="AMOUNT", text_color="#9CA3AF").grid(row=0, column=0, columnspan=3, pady=(18, 5))
        self.amount = ctk.CTkEntry(card, placeholder_text="0.00", height=44, justify="center", font=("Segoe UI", 18))
        self.amount.grid(row=1, column=0, columnspan=3, padx=24, pady=(0, 16), sticky="ew")
        self.amount.bind("<Return>", lambda _event: self.convert())
        ctk.CTkLabel(card, text="FROM", text_color="#9CA3AF").grid(row=2, column=0)
        ctk.CTkLabel(card, text="TO", text_color="#9CA3AF").grid(row=2, column=2)
        self.source = ctk.CTkOptionMenu(card, values=CURRENCIES, height=40)
        self.source.set("USD")
        self.source.grid(row=3, column=0, padx=(18, 5), pady=10, sticky="ew")
        self.target = ctk.CTkOptionMenu(card, values=CURRENCIES, height=40)
        self.target.set("INR")
        self.target.grid(row=3, column=2, padx=(5, 18), pady=10, sticky="ew")
        ctk.CTkButton(card, text="⇄", width=46, command=self.swap).grid(row=3, column=1)
        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.grid(row=4, column=0, columnspan=3, pady=(5, 18))
        self.convert_button = ctk.CTkButton(actions, text="Convert", width=150, height=40, command=self.convert)
        self.convert_button.pack(side="left", padx=5)
        ctk.CTkButton(actions, text="Clear", width=90, height=40, fg_color="#374151", command=self.clear).pack(side="left", padx=5)

        result = ctk.CTkFrame(self, corner_radius=16)
        result.grid(row=2, column=0, padx=22, pady=8, sticky="ew")
        ctk.CTkLabel(result, text="CONVERSION RESULT", text_color="#9CA3AF").pack(pady=(16, 4))
        self.result = ctk.CTkLabel(result, text="Enter an amount to get started", font=("Segoe UI", 21, "bold"), wraplength=680)
        self.result.pack(padx=14, pady=8)
        self.rate = ctk.CTkLabel(result, text="Rates provided by ExchangeRate-API", text_color="#9CA3AF")
        self.rate.pack(pady=(0, 15))

        history_frame = ctk.CTkFrame(self, corner_radius=16)
        history_frame.grid(row=3, column=0, padx=22, pady=8, sticky="nsew")
        history_frame.grid_columnconfigure(0, weight=1)
        history_frame.grid_rowconfigure(1, weight=1)
        row = ctk.CTkFrame(history_frame, fg_color="transparent")
        row.grid(row=0, column=0, padx=16, pady=(12, 6), sticky="ew")
        ctk.CTkLabel(row, text="Recent conversions", font=("Segoe UI", 16, "bold")).pack(side="left")
        ctk.CTkButton(row, text="Clear history", width=100, height=28, fg_color="#374151", command=self.clear_history).pack(side="right")
        self.history_box = ctk.CTkTextbox(history_frame, height=110, wrap="word")
        self.history_box.grid(row=1, column=0, padx=14, pady=(0, 14), sticky="nsew")
        self.show_history()
        self.status = ctk.CTkLabel(self, text="Ready", text_color="#9CA3AF", anchor="w")
        self.status.grid(row=4, column=0, padx=28, pady=(2, 12), sticky="ew")
        self.amount.focus_set()
        self.after(100, self.process_completed)

    def swap(self) -> None:
        source, target = self.source.get(), self.target.get()
        self.source.set(target)
        self.target.set(source)

    def convert(self) -> None:
        try:
            amount = Decimal(self.amount.get().strip())
        except (InvalidOperation, ValueError):
            messagebox.showerror("Invalid amount", "Enter a valid number, such as 125.50.", parent=self)
            self.amount.focus_set()
            return
        if not amount.is_finite() or amount < 0:
            messagebox.showerror("Invalid amount", "Amount must be finite and non-negative.", parent=self)
            return
        source, target = self.source.get(), self.target.get()
        self.convert_button.configure(state="disabled", text="Fetching rates…")
        self.status.configure(text=f"Getting {source} rates…", text_color="#60A5FA")
        future = self.executor.submit(get_exchange_rates, source)
        future.add_done_callback(
            lambda result: self.completed.put((result, amount, source, target))
        )

    def process_completed(self) -> None:
        """Apply worker results on Tk's main thread only."""
        if self.closing:
            return
        while True:
            try:
                result, amount, source, target = self.completed.get_nowait()
            except Empty:
                break
            self.finish(result, amount, source, target)
        self.after(100, self.process_completed)

    def finish(self, future, amount: Decimal, source: str, target: str) -> None:
        self.convert_button.configure(state="normal", text="Convert")
        try:
            rates = future.result()
            value = rates.get(target)
            if value is None:
                raise ExchangeRateError(f"The provider does not support {target}.")
        except (ExchangeRateError, ValueError) as exc:
            self.status.configure(text="Could not update rates", text_color="#F87171")
            messagebox.showerror("Exchange rate unavailable", str(exc), parent=self)
            return
        converted = amount * Decimal(str(value))
        self.result.configure(text=f"{amount:,.2f} {source}  →  {converted:,.2f} {target}")
        self.rate.configure(text=f"1 {source} = {value:,.6g} {target}  ·  Updated {fetched_at_utc()}")
        self.status.configure(text="Rates updated", text_color="#34D399")
        self.history.append(f"{amount:,.2f} {source}  →  {converted:,.2f} {target}")
        self.history = self.history[-50:]
        self.show_history()

    def show_history(self) -> None:
        self.history_box.configure(state="normal")
        self.history_box.delete("1.0", "end")
        lines = chr(10).join(reversed(self.history[-10:])) if self.history else "No conversions yet."
        self.history_box.insert("end", lines)
        self.history_box.configure(state="disabled")

    def clear_history(self) -> None:
        self.history.clear()
        self.show_history()

    def clear(self) -> None:
        self.amount.delete(0, "end")
        self.result.configure(text="Enter an amount to get started")
        self.rate.configure(text="Rates provided by ExchangeRate-API")
        self.status.configure(text="Ready", text_color="#9CA3AF")
        self.amount.focus_set()

    def close(self) -> None:
        self.closing = True
        self.executor.shutdown(wait=False, cancel_futures=True)
        self.destroy()

if __name__ == "__main__":
    CurrencyConverter().mainloop()
