def evaluate_status(subscription, total_usage):
    previous_status = subscription["status"]
    usage_limit = subscription["usage_limit_gb"]

    if previous_status == "CANCELLED":
        return "CANCELLED"

    if total_usage > 1.5 * usage_limit:
        return "SUSPENDED"

    if previous_status == "SUSPENDED" and total_usage <= usage_limit:
        return "ACTIVE"

    return previous_status