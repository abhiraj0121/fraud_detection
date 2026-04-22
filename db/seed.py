import random
import numpy as np
import pandas as pd
from faker import Faker
import psycopg2
from datetime import datetime, timedelta

fake = Faker()

DB_CONFIG = {
    "dbname": "fraud_db",
    "user": "fraud_user",
    "password": "fraud_pass",
    "host": "192.168.71.143",  # change to "db" in Docker
    "port": 5555,
}

conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()

# -----------------------------
# CONFIG
# -----------------------------
NUM_CUSTOMERS = 1500
ACCOUNTS_PER_CUSTOMER = (1, 2)
DEVICES_PER_CUSTOMER = (1, 3)
TRANSACTIONS = 5000
LOGINS = 6000

# -----------------------------
# STORAGE
# -----------------------------
customers = []
accounts = []
devices = []

# =========================================================
# 1. CUSTOMERS
# =========================================================
for i in range(1, NUM_CUSTOMERS + 1):

    customers.append(
        (
            i,
            f"User_{i}",
            random.randint(18, 75),
            random.choice(["M", "F"]),
            random.choice(["Bagmati", "Koshi", "Madhesh", "Gandaki", "Lumbini"]),
            fake.city(),
            random.choice(["Govt", "Private", "Student", "Business", "Retired"]),
            random.randint(20000, 500000),
            random.choice(["complete", "incomplete"]),
            fake.date_between(start_date="-2y", end_date="today"),
        )
    )

cur.executemany(
    """
INSERT INTO customers VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
ON CONFLICT (customer_id) DO NOTHING
""",
    customers,
)

print("✅ Customers inserted")

# =========================================================
# 2. ACCOUNTS
# =========================================================
acc_id = 1
for c in customers:

    for _ in range(random.randint(*ACCOUNTS_PER_CUSTOMER)):

        accounts.append(
            (
                acc_id,
                c[0],
                random.choice(["savings", "current"]),
                round(random.uniform(1000, 500000), 2),
                "active",
                fake.date_between("-2y", "today"),
            )
        )

        acc_id += 1

cur.executemany(
    """
INSERT INTO accounts VALUES (%s,%s,%s,%s,%s,%s)
""",
    accounts,
)

print("✅ Accounts inserted")

# =========================================================
# 3. DEVICES
# =========================================================
dev_id = 1
for c in customers:

    for _ in range(random.randint(*DEVICES_PER_CUSTOMER)):

        devices.append(
            (
                dev_id,
                c[0],
                random.choice(["Android", "iPhone", "Web", "ATM"]),
                fake.date_between("-2y", "today"),
                random.choice([0, 1]),
            )
        )

        dev_id += 1

cur.executemany(
    """
INSERT INTO devices VALUES (%s,%s,%s,%s,%s)
""",
    devices,
)

print("✅ Devices inserted")

# =========================================================
# 4. LOGIN HISTORY
# =========================================================
logins = []

for i in range(1, LOGINS + 1):

    c = random.choice(customers)
    d = random.choice([x for x in devices if x[1] == c[0]])

    logins.append(
        (
            i,
            c[0],
            fake.date_time_between("-1y", "now"),
            fake.ipv4(),
            random.choice(["Kathmandu", "Pokhara", "Birgunj", "Foreign"]),
            random.choice([0, 1]),
            d[0],
        )
    )

cur.executemany(
    """
INSERT INTO login_history VALUES (%s,%s,%s,%s,%s,%s,%s)
""",
    logins,
)

print("✅ Login history inserted")

# =========================================================
# 5. TRANSACTIONS
# =========================================================
txns = []

for i in range(1, TRANSACTIONS + 1):

    acc = random.choice(accounts)
    cust_id = acc[1]
    dev = random.choice([x for x in devices if x[1] == cust_id])

    txn_time = fake.date_time_between("-1y", "now")

    txns.append(
        (
            fake.uuid4()[:10],
            acc[0],
            cust_id,
            round(random.uniform(100, 50000), 2),
            random.choice(["POS", "QR", "ATM", "Salary", "Transfer"]),
            random.choice(["Web", "Mobile", "ATM"]),
            txn_time,
            random.choice(["Kathmandu", "Pokhara", "Birgunj", "Butwal"]),
            dev[0],
            1 if txn_time.weekday() >= 5 else 0,
            random.choice([0, 0, 0, 1]),  # imbalanced fraud (realistic)
        )
    )

cur.executemany(
    """
INSERT INTO transactions VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
""",
    txns,
)

print("✅ Transactions inserted")

# -----------------------------
# COMMIT
# -----------------------------
conn.commit()
conn.close()

print("🚀 DATABASE FULLY POPULATED")
