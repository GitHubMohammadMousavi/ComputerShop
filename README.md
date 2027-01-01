# ComputerShop


A Python-based Computer Shop Management System using SQLite and REST API.


This project is a command-line application designed to manage computer shop products. It supports product management, database storage, and importing products from an external REST API.

## Features

-

 Add new products

- Display all products

- Search products by ID

- Update product prices and stock quantities

- Delete products with confirmation

- Prevent duplicate products based on product name

- Store product information in an SQLite database

- Import products from an external REST API

- Handle common input and connection errors

## Technologies Used


- Python 3.8+

- SQLite

- Requests

- REST API

- JSON



## Project Structure

```text

ComputerShop/

¦

+-- main.py

+-- database.py

+-- product.py

+-- api_client.py

+-- .gitignore

+-- README.md

```


## Installation


### 1. Clone the repository

```bash

git clone https://github.com/GitHubMohammadMousavi/ComputerShop.git

```



### 2. Navigate to the project directory



```bash

cd ComputerShop

```


### 3. Create a virtual environment



```bash

python -m venv .venv

```


### 4. Activate the virtual environment (Windows)


```bash

.venv\Scripts\activate

```


### 5. Install dependencies


```bash

python -m pip install requests

```


### 6. Run the application


```bash

python main.py

```


The SQLite database and products table are created automatically when the application starts.
## Application Menu



The application provides the following options:


1. Add Product

2. Show Products

3. Search Product

4. Update Product

5. Remove Product

6. Import Products From API

7. Exit


## API Integration


The application uses the DummyJSON Products API to retrieve product information.


API Endpoint:


https://dummyjson.com/products?limit=10


Retrieved products are converted into Python objects and stored in the SQLite database.


Duplicate products are skipped during import.


An internet connection is required to import products from the API.


## Database


The application uses SQLite for persistent data storage.


The database file (`shop.db`) is created locally and is not included in this repository.



## Author



**Mohammad Mousavi**



GitHub: https://github.com/GitHubMohammadMousavi



---



This project is developed as a practical Python programming project.
