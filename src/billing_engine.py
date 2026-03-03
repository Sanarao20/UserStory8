def calculate_bill(subscription, total_usage):
    status = subscription["status"]
    monthly_fee = subscription["monthly_fee"]
    usage_limit = subscription["usage_limit_gb"]

    if status == "CANCELLED":
        return 0, 0

    if status == "SUSPENDED":
        return monthly_fee, max(0, total_usage - usage_limit)

    if total_usage <= usage_limit:
        return monthly_fee, 0
    else:
        overage = total_usage - usage_limit
        return monthly_fee + (overage * 10), overage