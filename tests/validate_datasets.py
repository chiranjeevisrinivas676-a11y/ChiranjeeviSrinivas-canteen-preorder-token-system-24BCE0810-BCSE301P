import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASETS_DIR = ROOT / "datasets"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATASETS_DIR / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def validate() -> None:
    menu = read_csv("canteen_menu.csv")
    orders = read_csv("sample_orders.csv")
    tokens = read_csv("token_queue_log.csv")
    stories = read_csv("user_stories_backlog.csv")

    assert len(menu) >= 10, "Expected at least 10 menu items"
    assert len(orders) >= 10, "Expected at least 10 sample orders"
    assert len(stories) >= 10, "Expected at least 10 user stories"

    order_ids = {row["order_id"] for row in orders}
    token_nos = [row["token_no"] for row in tokens]
    assert len(token_nos) == len(set(token_nos)), "Duplicate token numbers found"

    for row in tokens:
        assert row["order_id"] in order_ids, f"Unknown order_id {row['order_id']}"

    for row in orders:
        if row["payment_status"] != "PAID":
            assert row["token_no"] == "NONE", (
                f"Non-paid order {row['order_id']} must not receive a token"
            )

    print(
        f"Validated {len(menu)} menu items, {len(orders)} orders, "
        f"{len(tokens)} token logs, and {len(stories)} user stories."
    )


if __name__ == "__main__":
    validate()
