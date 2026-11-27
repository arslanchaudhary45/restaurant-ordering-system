# Restaurant Ordering System

Browse menus, customize orders and track order status. Data is stored in `menu.json` next to the code. Use it from the
command line or from the web app below.

## Web app

```bash
cd restaurant-ordering-system
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser. The web app covers browsing the menu, placing a customized order, and tracking each order from received to delivered. Set
the `PORT` environment variable to run on a different port.

## Requirements

- Python 3.12+
- Flask (for the web app only; see `requirements.txt`)

## Command line

```bash
cd restaurant-ordering-system
python3 restaurant.py --help
```

## Commands

### Add a record

```bash
python3 restaurant.py add --name "Seekh Kabab" --category Starters --price 500 --description "Beef seekh kabab, 4 pieces."
```

### List records

```bash
python3 restaurant.py list
python3 restaurant.py list --search "keyword"
python3 restaurant.py list --category Mains
python3 restaurant.py orders
```

### Show one record

```bash
python3 restaurant.py show 1
```

### Edit a record

```bash
python3 restaurant.py edit 1 --price 500
```

### Delete a record

```bash
python3 restaurant.py delete 1
```

### Statistics

```bash
python3 restaurant.py stats
```

### Place an order

```bash
python3 restaurant.py order --customer "Arslan Nasir" --item 1:2 --item 2:1 --note "Extra spicy"
python3 restaurant.py orders
python3 restaurant.py set-status 1 --status preparing
```


## Data

Records are saved in `menu.json` in this folder. Each record has an id,
the fields listed above, and a creation date. The file ships with a
small set of clearly-labelled demo records so the interface is not
empty on first run; delete them from the web UI or with
`python3 restaurant.py delete <id>` to start fresh.
