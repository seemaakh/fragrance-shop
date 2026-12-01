# The Fragrance Shop

A perfume store built with Django, for my 4th semester Python programming project. Prices are in Rs and the address form uses Nepal's provinces.

![Home page](docs/screenshots/home.png)

## Features

- Browse perfumes by category (Men / Women / Unisex) and search by name or description
- Best sellers on the home page, and sale prices on products
- Register and log in, with shipping details saved to your profile
- Cart that works for guests and carries over after login
- Checkout with cash on delivery
- Admin can track shipped and not-shipped orders
- A small scent quiz that recommends two perfumes from your answers

![Best sellers](docs/screenshots/best-sellers.png)

![About page](docs/screenshots/about.png)

## Built with

Django 5.1, PostgreSQL, Bootstrap, Pillow

## Running it

You need Python 3.12 and PostgreSQL.

```
git clone https://github.com/seemaakh/fragrance-shop.git
cd fragrance-shop
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create an empty Postgres database, then copy `ecom/local_settings.example.py` to `ecom/local_settings.py` and fill in your secret key and database password (this file is git-ignored).

```
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The site starts empty. Log in at `/admin` and add categories, products and quiz questions. If port 8000 is taken, use `runserver 8001`.

## Still to do

Online payment (eSewa / Khalti), a smarter quiz, and tests. `DEBUG` is on, so it's not ready for deployment yet.
