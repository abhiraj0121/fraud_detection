CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    full_name TEXT,
    age INT,
    gender TEXT,
    province TEXT,
    district TEXT,
    occupation TEXT,
    income FLOAT,
    kyc_status TEXT,
    created_at DATE
);

CREATE TABLE accounts (
    account_id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    account_type TEXT,
    balance FLOAT,
    status TEXT,
    created_at DATE
);

CREATE TABLE devices (
    device_id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    device_type TEXT,
    first_seen DATE,
    trusted INT
);

CREATE TABLE login_history (
    login_id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    login_time TIMESTAMP,
    ip_address TEXT,
    location TEXT,
    success INT,
    device_id INT REFERENCES devices(device_id)
);

CREATE TABLE transactions (
    txn_id TEXT PRIMARY KEY,
    account_id INT REFERENCES accounts(account_id),
    customer_id INT REFERENCES customers(customer_id),
    amount FLOAT,
    txn_type TEXT,
    channel TEXT,
    txn_time TIMESTAMP,
    location TEXT,
    device_id INT REFERENCES devices(device_id),
    is_weekend INT,
    fraud_label INT
);