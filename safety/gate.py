def authorize(action):
    blocked={"actuate","robot_command","disable_limit","safety_override"}
    return {"allowed":action not in blocked,"reason":"physical execution outside scope" if action in blocked else "reviewable"}
