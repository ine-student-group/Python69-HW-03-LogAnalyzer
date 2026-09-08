def analyze_user_activity(log_file_path: str) -> dict:
    action_counts = {}
    user_total_duration = {}
    login_durations = []
    users = set()

  
    with open(log_file_path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split()
            if len(parts) != 4:
                continue

            timestamp_str, user_id, action, duration_str = parts

            
            if len(timestamp_str) != 19 or timestamp_str[10] != "T":
                continue
            date_part, time_part = timestamp_str.split("T")
            date_pieces = date_part.split("-")
            time_pieces = time_part.split(":")
            if len(date_pieces) != 3 or len(time_pieces) != 3:
                continue
            if not all(p.isdigit() for p in date_pieces + time_pieces):
                continue

            
            try:
                duration = float(duration_str)
            except ValueError:
                continue

            
            users.add(user_id)
            action_counts[action] = action_counts.get(action, 0) + 1
            user_total_duration[user_id] = user_total_duration.get(user_id, 0.0) + duration

            
            if action == "login":
                login_durations.append(duration)

    
    most_active_user = None
    if user_total_duration:
        best_user = None
        best_total = None
        for user_id, total in user_total_duration.items():
            if best_total is None or total > best_total:
                best_total = total
                best_user = user_id
        most_active_user = best_user

    
    if login_durations:
        average_session_time = sum(login_durations) / len(login_durations)
    else:
        average_session_time = 0.0

    return {
        "total_users": len(users),
        "action_counts": action_counts,
        "most_active_user": most_active_user,
        "average_session_time": average_session_time,
    }

if __name__ == "__main__":
  import os
  from pprint import pprint

  base_dir = os.path.dirname(os.path.abspath(__file__))
  log_path = os.path.join(base_dir, "activity.log")

  result = analyze_user_activity(log_path)
  pprint(result)
