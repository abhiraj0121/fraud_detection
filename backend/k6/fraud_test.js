import http from 'k6/http';

export default function () {
    const payload = JSON.stringify({
        customer_id: 55,
        account_id: 2,
        amount: 65000,
        txn_type: "QR",
        channel: "Mobile",
        location: "Foreign",
        device_id: 99
    });

    http.post(
        "http://localhost:1234/api/check-transaction",
        payload,
        { headers: { "Content-Type": "application/json" } }
    );
}