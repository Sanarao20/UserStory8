import csv
import json

def generate_billing_output(file_path, results):
    fieldnames = [
        "subscription_id",
        "customer_id",
        "plan",
        "total_usage_gb",
        "overage_gb",
        "total_bill",
        "final_status",
    ]

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


def generate_summary(file_path, results):
    total_subscriptions = len(results)
    total_revenue = sum(r["total_bill"] for r in results)
    average_bill = total_revenue / total_subscriptions if total_subscriptions else 0

    summary = {
        "total_subscriptions": total_subscriptions,
        "active_subscriptions": sum(1 for r in results if r["final_status"] == "ACTIVE"),
        "suspended_subscriptions": sum(1 for r in results if r["final_status"] == "SUSPENDED"),
        "cancelled_subscriptions": sum(1 for r in results if r["final_status"] == "CANCELLED"),
        "total_revenue": total_revenue,
        "average_bill": average_bill,
    }

    with open(file_path, "w") as file:
        json.dump(summary, file, indent=4)