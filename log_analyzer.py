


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




test_line = RAW_LOGS[0]

print(parse_log_line(test_line))
print(parse_log_line(RAW_LOGS[4]))
print(parse_log_line(RAW_LOGS[-1]))
