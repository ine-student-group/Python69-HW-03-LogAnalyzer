from collections import Counter


def analyze_user_activity(log_file_path: str) -> dict:
    users = set()
    action_counts = Counter()
    user_durations = {}

    with open(log_file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()

            if len(parts) != 4:
                continue

            timestamp, user_id, action, duration = parts
            duration = int(duration)

            users.add(user_id)
            action_counts[action] += 1
            user_durations[user_id] = (
                user_durations.get(user_id, 0) + duration
            )

    most_active_user = max(
        user_durations,
        key=user_durations.get
    )

    login_times = []

    for line in open(log_file_path, "r", encoding="utf-8"):
        parts = line.strip().split()

        if len(parts) == 4:
            timestamp, user_id, action, duration = parts

            if action in ["login", "เข้าสู่ระบบ"]:
                login_times.append(int(duration))

    average_session_time = (
        sum(login_times) / len(login_times)
        if login_times else 0.0
    )

    return {
        "action_counts": dict(action_counts),
        "average_session_time": average_session_time,
        "most_active_user": most_active_user,
        "จำนวนผู้ใช้ทั้งหมด": len(users)
    }


if __name__ == "__main__":
    result = analyze_user_activity("activity.log")

    from pprint import pprint
    pprint(result)
