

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


def read_logs_from_file(filepath):
    logs = []
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            logs.append(line.strip())
    return logs


def print_report(raw_logs):
    errors = get_errors(raw_logs)
    suspicious = find_suspicious_users(raw_logs)

    print("=== LOG ANALYSIS REPORT ===")
    print(f"Total lines: {len(raw_logs)}")
    print(f"Errors found: {len(errors)}")

    if len(suspicious) > 0:
        users_text = ", ".join(suspicious)
        print(f"Suspicious users: {users_text}")
    else:
        print("Suspicious users: None")


if __name__ == "__main__":
    logs_from_file = read_logs_from_file("server.log")
    print_report(logs_from_file)
