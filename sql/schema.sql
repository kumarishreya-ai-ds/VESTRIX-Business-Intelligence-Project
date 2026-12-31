
-- VESTRIX DATABASE STRUCTURE

CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    age INTEGER,
    city TEXT,
    registration_date TEXT,
    kyc_status TEXT,
    investment_status TEXT,
    investment_amount REAL
);

CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    payment_status TEXT,
    payment_method TEXT,
    payment_amount REAL,
    failure_reason TEXT,
    transaction_date TEXT,

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
);
