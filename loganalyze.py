def analyze_user_activity(log_file_path: str) -> dict:
    users = set()
    action_counts = {}
    user_durations = {}
    
    login_duration_total = 0.0
    login_count = 0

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
                
                if action == "login":
                    login_duration_total += duration
                    login_count += 1
                    
    except FileNotFoundError:
        pass

    if not users:
        return {
            "total_users": 0,
            "action_counts": {},
            "most_active_user": None,
            "average_session_time": 0.0
        }

    most_active_user = max(user_durations, key=user_durations.get)
    
    if login_count > 0:
        average_session_time = round(login_duration_total / login_count, 1)
    else:
        total_all = sum(user_durations.values())
        average_session_time = round(total_all / len(users), 1)

    return {
        "total_users": len(users),
        "action_counts": action_counts,
        "most_active_user": most_active_user,
        "average_session_time": average_session_time
    }

if __name__ == "__main__":
    result = analyze_user_activity("activity.log")
    from pprint import pprint
    pprint(result)