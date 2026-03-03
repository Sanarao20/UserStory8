import os
import logging
from loader import load_subscriptions, load_usage
from usage_aggregator import aggregate_usage
from billing_engine import calculate_bill
from status_engine import evaluate_status
from reporter import generate_billing_output, generate_summary


# --------------------------------------------------
# PATH SETUP (SAFE ABSOLUTE PATHS)
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Ensure logs directory exists
os.makedirs(LOG_DIR, exist_ok=True)

# File Paths
SUBSCRIPTIONS_FILE = os.path.join(DATA_DIR, "subscriptions.csv")
USAGE_FILE = os.path.join(DATA_DIR, "usage.csv")
BILLING_OUTPUT_FILE = os.path.join(BASE_DIR, "billing_output.csv")
SUMMARY_FILE = os.path.join(BASE_DIR, "billing_summary.json")
LOG_FILE = os.path.join(LOG_DIR, "billing.log")


# --------------------------------------------------
# LOGGING CONFIGURATION
# --------------------------------------------------

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------

def main():
    logger.info("Billing process started")

    # Load data
    subscriptions = load_subscriptions(SUBSCRIPTIONS_FILE)
    usage_records = load_usage(USAGE_FILE)

    logger.info(f"Loaded {len(subscriptions)} subscriptions")
    logger.info(f"Loaded {len(usage_records)} usage records")

    # Aggregate usage
    usage_summary = aggregate_usage(usage_records)

    results = []

    for sub in subscriptions:
        sub_id = sub["subscription_id"]

        total_usage = usage_summary.get(sub_id, 0)

        total_bill, overage = calculate_bill(sub, total_usage)
        final_status = evaluate_status(sub, total_usage)

        results.append({
            "subscription_id": sub_id,
            "customer_id": sub["customer_id"],
            "plan": sub["plan"],
            "total_usage_gb": total_usage,
            "overage_gb": overage,
            "total_bill": total_bill,
            "final_status": final_status,
        })

    # Generate outputs
    generate_billing_output(BILLING_OUTPUT_FILE, results)
    generate_summary(SUMMARY_FILE, results)

    logger.info("Billing process completed successfully")
    print("Billing process completed successfully.")


if __name__ == "__main__":
    main()