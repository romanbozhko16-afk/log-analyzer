
RAW_LOGS = [
    "[10:01:12] INFO user=alex Login success",
    "[10:02:05] ERROR user=ivan Failed login",
    "[10:02:18] ERROR user=ivan Failed login",
    "[10:03:01] WARNING user=maria Slow response",
    "[10:03:45] ERROR user=ivan Failed login",
    "[10:04:10] ERROR user=alex Payment timeout",
    "[10:05:00] INFO user=maria Logout",
    "BROKEN LINE WITHOUT FORMAT"
]


def parse_log_line(line):
    parts = line.split(" ", 3)
    if len(parts) < 4:
        return None
    time_str = parts[0].strip("[]")
    level = parts[1]
    user_part = parts[2]
    if not user_part.startswith("user="):
        return None
    else:
        user_part = user_part.replace("user=", "")
    message = parts[3]
    return {
        "time": time_str,
        "level": level,
        "user": user_part,
        "message": message
    }


def get_errors(raw_logs):
    errors = []
    for line in raw_logs:
        parsed = parse_log_line(line)
        if parsed is not None and parsed["level"] == "ERROR":
            errors.append(parsed)
    return errors


def find_suspicious_users(raw_logs, threshold=3):
    errors = get_errors(raw_logs)
    failed_counts = {}
    for error in errors:
        if error["message"] == "Failed login":
            user = error["user"]
            if user in failed_counts:
                failed_counts[user] = failed_counts[user] + 1
            else:
                failed_counts[user] = 1
    suspicious = []
    for user, count in failed_counts.items():
        if count >= threshold:
            suspicious.append(user)
    return suspicious




print(find_suspicious_users(RAW_LOGS))
