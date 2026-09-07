def analyze_user_activity(log_file_path: str) -> dict:
  from collections import defaultdict

  action_counts = defaultdict(int)
  user_durations = defaultdict(float)
  session_times = []

  with open(log_file_path, "r", encoding="utf-8") as f:
    for line in f:
      line = line.strip()
      if not line:
        continue

      parts = line.split()
      if len(parts) >= 4:
        _, user_id, action, duration_str = parts[:4]
        duration = float(duration_str)

        action_counts[action] += 1

    
        user_durations[user_id] += duration

        if action == "login":
          session_times.append(duration)

  
  most_active_user = (
      max(user_durations, key=user_durations.get) if user_durations else None
  )

  average_session_time = (
      sum(session_times) / len(session_times) if session_times else 0.0
  )

  return {
      "action_counts": dict(action_counts),
      "average_session_time": average_session_time,
      "most_active_user": most_active_user,
      "total_users": len(user_durations),
  }


if __name__ == "__main__":
  import os
  from pprint import pprint

  base_dir = os.path.dirname(os.path.abspath(__file__))
  log_path = os.path.join(base_dir, "activity.log")

  result = analyze_user_activity(log_path)
  pprint(result)


# {'action_counts': {'login': 2, 'logout': 2, 'submit': 1, 'view': 2},
#  'average_session_time': 160.0,
#  'most_active_user': 'u002',
#  'total_users': 2}
