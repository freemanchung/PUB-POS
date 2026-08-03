# British Pub POS

A terminal-based point-of-sale system designed for pubs and cocktail bars. Built with Python, object-oriented programming, SQLite and pytest. 

## Features

- Customisable pub drinks menu
- Manager controls for adding, editing and removing menu items
- Draught ales, cocktails, soft drinks and other categories
- Order quantities and table assignment
- Automatic promotions such as `2 for £13`
- Cash and card checkout
- Text receipt generation
- SQLite menu and sales persistence
- Sales reports and best-selling item analysis
- Automated tests with pytest

## Screenshots

### Cashier and menu

![Cashier menu](docs/menu.png)

### Checkout and promotions

![Checkout](docs/checkout.png)

### Sales reporting

![Sales reports](docs/report.png)

## Project Structure

```text
PUB-POS/
├── models/             # Item, Menu, Order and Sale classes
├── tests/              # Automated pytest tests
├── database.py         # SQLite schema and persistence
├── reports.py          # Sales reporting queries
├── storage.py          # JSON loading and receipt storage
├── setup_database.py   # Database setup and sample-menu import
└── main.py             # Terminal interface

## What I Learned 
- Object-oriented Python design
- Relational database modelling
- SQL joins and aggregation
- Database transactions
- JSON loading and file handling
- Automated testing with pytest
- Separating application logic from persistence
- Git-based project development

## Future Improvements
- Graphical or web-based interface
- Staff authentication and permissions
- Inventory and stock management
- Flexible promotion objects
- Formal database migrations