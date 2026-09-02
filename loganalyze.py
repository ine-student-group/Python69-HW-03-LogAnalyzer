
def analyze_user_activity(log_file_path: str) -> dict:
    action_counts = {}
    users = set()
    user_durations = {}
    session_times = []

    try:
        with open(log_file_path, "r") as file:
            for line in file:
                parts = line.strip().split()

                # ข้ามบรรทัดที่ข้อมูลไม่ครบ
                if len(parts) != 4:
                    continue

                timestamp, user_id, action, duration = parts

                # ตรวจสอบ duration ว่าเป็นตัวเลขหรือไม่
                try:
                    duration = int(duration)
                except ValueError:
                    continue

                # เก็บ user
                users.add(user_id)

                # นับจำนวน action
                if action not in action_counts:
                    action_counts[action] = 0

                action_counts[action] += 1

                # เก็บเวลารวมของแต่ละ user
                if user_id not in user_durations:
                    user_durations[user_id] = 0

                user_durations[user_id] += duration

                # เก็บเวลา session
                if action == "login":
                    session_times.append(duration)

    except FileNotFoundError:
        return {
            "total_users": 0,
            "action_counts": {},
            "most_active_user": None,
            "average_session_time": 0.0
        }

    # หา user ที่มีเวลาใช้งานรวมมากที่สุด
    if user_durations:
        most_active_user = max(
            user_durations,
            key=user_durations.get
        )
    else:
        most_active_user = None

    # ค่าเฉลี่ยเวลา session
    if session_times:
        average_session_time = sum(session_times) / len(session_times)
    else:
        average_session_time = 0.0

    return {
        "action_counts": action_counts,
        "average_session_time": average_session_time,
        "most_active_user": most_active_user,
        "total_users": len(users)
    }


if __name__ == "__main__":
    result = analyze_user_activity("activity.log")

    from pprint import pprint
    pprint(result)


