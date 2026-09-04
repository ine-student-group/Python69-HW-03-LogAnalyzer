def analyze_user_activity(log_file_path: str) -> dict:
    users = set()
    actions = {}
    user_duration = {}
    login_time = 0
    
    try:
        with open(log_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                data = line.split()
                if len(data) != 4:
                    continue
                
                ts, uid, act, dur = data
                
                try:
                    dur = float(dur)
                except ValueError:
                    continue
                    
                users.add(uid)
                actions[act] = actions.get(act, 0) + 1
                
                user_duration[uid] = user_duration.get(uid, 0) + dur
                
                if act == 'login':
                    login_time += dur
                    
    except FileNotFoundError:
        pass 

    if not users:
        return {
            "total_users": 0,
            "action_counts": {},
            "most_active_user": None,
            "average_session_time": 0.0
        }

    top_user = max(user_duration, key=user_duration.get)
    
    avg_time = login_time / len(users)

    return {
        "total_users": len(users),
        "action_counts": actions,
        "most_active_user": top_user,
        "average_session_time": round(avg_time, 1)
    }

if __name__ == "__main__":
    result = analyze_user_activity("activity.log")
    from pprint import pprint
    pprint(result)