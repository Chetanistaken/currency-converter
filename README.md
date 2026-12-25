# Currency Converter

A lightweight Python desktop and command-line currency converter. The desktop app is built with CustomTkinter and retrieves current exchange rates from the free [ExchangeRate-API open endpoint](https://www.exchangerate-api.com/docs/free).

## Features

- Convert among 40+ commonly used currencies
- Live rates fetched from the selected base currency
- Responsive desktop UI with swap, clear, and recent conversion history
- Network calls run in the background so the window stays responsive
- Command-line conversion mode
- Clear input and network error messages

Rates are estimates from the provider and may be delayed. This app is intended for informational use.

## Requirements

- Python 3.10 or newer
- Internet connection for live rates

## Install

```bash
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the desktop app

```bash
python gui.py
```

## Run the command-line app

```bash
python main.py
```

## Project structure

```text
currency-converter/
├── api.py           # Exchange rate client and error handling
├── gui.py           # CustomTkinter desktop app
├── main.py          # Command-line app
├── requirements.txt
└── assets/          # Optional app assets
```

## Troubleshooting

- **Could not reach service:** Check your internet connection and try again. Requests time out after 10 seconds.
- **Currency not supported:** The available list reflects the provider's supported codes; the API validates the selected base currency.
- **Tkinter unavailable:** Install Python from python.org or your operating system package manager with Tk support included.

## License

No license has been specified yet. Ask the repository owner to choose one before redistributing the project.
