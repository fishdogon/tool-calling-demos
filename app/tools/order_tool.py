import json
from pathlib import Path

def get_order_info(order_id: str) -> dict:
    data_path = Path(__file__).resolve().parents[2] / "data" / "orders.json"

    with open(data_path, "r", encoding="utf-8") as f:
        orders = json.load(f)

    for order in orders:
        if order["order_id"] == order_id:
            return order

    return {
        "order_id": order_id,
        "status": "not_found",
        "amount": None,
        "parking_lot": None
    }