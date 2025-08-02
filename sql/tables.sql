USE ecommerce_db;

CREATE TABLE customers(
	CustomerID INT PRIMARY KEY AUTO_INCREMENT,
    Country VARCHAR(50)
);

LOAD DATA LOCAL INFILE 'C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

CREATE TABLE products (
    StockCode VARCHAR(20) PRIMARY KEY,
    Description VARCHAR(255),
    UnitPrice DECIMAL(10, 2)
);

LOAD DATA LOCAL INFILE 'C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/products.csv'
INTO TABLE products
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

CREATE TABLE invoices (
    InvoiceNo VARCHAR(20) PRIMARY KEY,
    CustomerID INT,
    InvoiceDate DATETIME,
    IsCancelled BOOLEAN
);

LOAD DATA LOCAL INFILE 'C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/invoices.csv'
INTO TABLE invoices
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

-- Eliminar tabla anterior si es necesario (solo si aún no hay datos importantes)
DROP TABLE IF EXISTS invoice_items;

CREATE TABLE invoice_items (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Quantity INT,
    UnitPrice DECIMAL(10, 2),
    FOREIGN KEY (InvoiceNo) REFERENCES invoices(InvoiceNo),
    FOREIGN KEY (StockCode) REFERENCES products(StockCode)
);

-- Y luego importar el nuevo CSV que incluya UnitPrice:
LOAD DATA LOCAL INFILE 'C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/invoice_items.csv'
INTO TABLE invoice_items
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;


