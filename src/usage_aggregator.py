import logging
from datetime import datetime

logger = logging.getLogger(__name__)

TARGET_YEAR = 2024
TARGET_MONTH = 3

def aggregate_usage(usage_records):
    usage_summary = {}

    for record in usage_records:
        try:
            date_obj = datetime.strptime(record["usage_date"], "%Y-%m-%d")
        except Exception:
            logger.warning(f"Invalid date skipped: {record}")
            continue

        if date_obj.year == TARGET_YEAR and date_obj.month == TARGET_MONTH:
            sub_id = record["subscription_id"]
            usage_summary[sub_id] = usage_summary.get(sub_id, 0) + record.get("data_used_gb", 0)

    return usage_summary