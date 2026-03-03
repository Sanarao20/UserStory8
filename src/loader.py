import csv
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

def load_subscriptions(file_path):
    subscriptions = []
    try:
        with open(file_path, newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    row["monthly_fee"] = float(row.get("monthly_fee", 0) or 0)
                    row["usage_limit_gb"] = float(row.get("usage_limit_gb", 0) or 0)
                    subscriptions.append(row)
                except ValueError:
                    logger.error(f"Invalid numeric value in subscription row: {row}")
    except Exception as e:
        logger.error(f"Error loading subscriptions: {e}")
    return subscriptions


def load_usage(file_path):
    usage_records = []
    try:
        with open(file_path, newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    row["data_used_gb"] = float(row.get("data_used_gb", 0) or 0)
                    usage_records.append(row)
                except ValueError:
                    logger.error(f"Invalid numeric value in usage row: {row}")
    except Exception as e:
        logger.error(f"Error loading usage: {e}")
    return usage_records