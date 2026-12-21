-- ===== Dimension: Customers =====
CREATE TABLE dim_customer (
    customer_id    TEXT PRIMARY KEY,
    customer_name  TEXT NOT NULL,
    email          TEXT,
    phone_number   TEXT,
    city           TEXT NOT NULL
);

-- ===== Dimension: Products =====
CREATE TABLE dim_product (
    product_id     TEXT PRIMARY KEY,
    product_name   TEXT NOT NULL,
    category       TEXT NOT NULL,
    current_price  REAL
);


-- ===== Dimension: Date =====
CREATE TABLE dim_date (
    date        TEXT PRIMARY KEY,
    year        INTEGER NOT NULL,
    quarter     INTEGER NOT NULL,
    month       INTEGER NOT NULL,
    month_name  TEXT NOT NULL,
    day         INTEGER NOT NULL,
    day_name    TEXT NOT NULL
);

-- ===== Fact: Sales =====
CREATE TABLE fact_sales (
    sale_id       TEXT PRIMARY KEY,
    sale_date     TEXT NOT NULL,
    customer_id   TEXT NOT NULL,
    product_id    TEXT NOT NULL,
    quantity      INTEGER NOT NULL,
    unit_price    REAL NOT NULL,
    total_amount  REAL NOT NULL,
    FOREIGN KEY (sale_date)   REFERENCES dim_date(date),
    FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id),
    FOREIGN KEY (product_id)  REFERENCES dim_product(product_id)
);