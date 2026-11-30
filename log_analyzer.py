
RAW_LOGS = [
    "[10:01:12] INFO user=alex Login success",
    "[10:02:05] ERROR user=ivan Failed login",
    "[10:02:18] ERROR user=ivan Failed login",
    "[10:03:01] WARNING user-maria Slow response",
    "[10:03:45] ERROR user=ivan Failed login",
    "[10:04:10] ERROR user=alex Payment timeout",
    "[10:05:00] INFO user=maria Logout",
    "BROKEN LINE WITHOUT FORMAT"
]


def parse_log_line(line):
    pass









test_line = RAW_LOGS[0]

print(parse_log_line(test_line))
