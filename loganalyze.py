def analyze_user_activity(log_file_path: str) -> dict:
    users = set()
    action_counts = {}
    user_durations = {}
    total_duration = 0.0

    try:
        with open(log_file_path, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()

                if len(parts) != 4:
                    continue
                    
                timestamp, user_id, action, duration_str = parts

                try:
                    duration = float(duration_str)
                except ValueError:
                    continue

                users.add(user_id)
                action_counts[action] = action_counts.get(action, 0) + 1
                
                user_durations[user_id] = user_durations.get(user_id, 0.0) + duration
                total_duration += duration
                
    except FileNotFoundError:
        pass

    if not users:
        return {
            "action_counts": {},
            "average_session_time": 0.0,
            "most_active_user": None,
            "total_users": 0
        }

    most_active_user = max(user_durations, key=user_durations.get)
    
    average_session_time = round(total_duration / len(users), 1)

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