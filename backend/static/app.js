async function submitTxn(e) {
    e.preventDefault();

    const form = e.target;

    const data = {
        customer_id: parseInt(form.customer_id.value),
        account_id: parseInt(form.account_id.value),
        amount: parseFloat(form.amount.value),
        txn_type: form.txn_type.value,
        channel: form.channel.value,
        location: form.location.value,
        device_id: parseInt(form.device_id.value)
    };

    const res = await fetch("/api/check-transaction", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify(data)
    });

    const json = await res.json();

    document.getElementById("result").innerText =
        JSON.stringify(json, null, 2);
}