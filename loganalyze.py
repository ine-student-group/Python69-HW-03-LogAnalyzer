def analyze_user_activity(log_file_path: str) -> dict:
    total_users_set = set()
    action_counts = {}
    user_action_counts = {}
    user_session_times = {}

    try:
        with open(log_file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split()
                if len(parts) != 4:
                    continue

                timestamp, user_id, action, duration_str = parts

                try:
                    duration = float(duration_str)
                except ValueError:
                    continue

                total_users_set.add(user_id)

                action_counts[action] = action_counts.get(action, 0) + 1

                if user_id not in user_action_counts:
                    user_action_counts[user_id] = {}
                user_action_counts[user_id][action] = (
                    user_action_counts[user_id].get(action, 0) + 1
                )

                if user_id not in user_session_times:
                    user_session_times[user_id] = []
                user_session_times[user_id].append(duration)

    except FileNotFoundError:
        return {
            "total_users": 0,
            "action_counts": {},
            "most_active_user": None,
            "average_session_time": 0.0,
        }

    total_users = len(total_users_set)

    most_active_user = None
    max_actions = -1
    for u_id, actions in user_action_counts.items():
        total_acts = sum(actions.values())
        if total_acts > max_actions:
            max_actions = total_acts
            most_active_user = u_id

    all_durations = []
    for durations in user_session_times.values():
        all_durations.extend(durations)

    if len(all_durations) > 0:
        average_session_time = sum(all_durations) / len(all_durations)
    else:
        average_session_time = 0.0

    return {
        "total_users": total_users,
        "action_counts": action_counts,
        "most_active_user": most_active_user,
        "average_session_time": average_session_time,
    }

if __name__ == "__main__":
    result = analyze_user_activity("activity.log")
    from pprint import pprint
    pprint(result)

# {'action_counts': {'login': 2, 'logout': 2, 'submit': 1, 'view': 2},
#  'average_session_time': 160.0,
#  'most_active_user': 'u002',
#  'total_users': 2}
