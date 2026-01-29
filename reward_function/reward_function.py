def reward_function(params):
    # Read inputs
    tw = params['track_width']
    dc = params['distance_from_center']
    on_track = params['all_wheels_on_track']
    spd = params['speed']
    steer = abs(params['steering_angle'])
    wpts = params['waypoints']
    close = params['closest_waypoints']
    head = params['heading']

    # Fail fast if off track
    if not on_track:
        return 1e-3

    reward = 1.0

    # --- Keep near center ---
    marker_1 = 0.1 * tw
    marker_2 = 0.25 * tw
    if dc <= marker_1:
        reward += 1.0
    elif dc <= marker_2:
        reward += 0.3
    else:
        return 1e-3

    # --- Lookahead to anticipate turns ---
    prev = wpts[close[0]]
    nxt = wpts[close[1]]
    look = wpts[min(close[1]+2, len(wpts)-1)]
    dx = look[0] - prev[0]
    dy = look[1] - prev[1]
    track_dir = 0.0
    if abs(dx) > 1e-5:
        track_dir = (dy / dx) * 57.0  # rough slope->degrees
    diff = abs(track_dir - head)
    if diff > 180:
        diff = 360 - diff

    # --- Sharp turn handling ---
    if diff > 25:  # sharp turn
        # Only allow ±30° at 0.7 m/s
        if (steer == 30 or steer == -30) and spd <= 0.7:
            reward += 4.0  # perfect
        else:
            return 1e-3  # penalize all wrong actions
    # --- Gentle curve handling ---
    elif diff > 10:  # gentle turn
        if (steer <= 20) and spd <= 2.0:
            reward += 2.0
        else:
            reward *= 0.7
    # --- Straight handling ---
    else:
        if steer == 0 and spd >= 3.5:
            reward += 3.0  # encourage max speed
        else:
            reward += (spd / 3.5) * 2.0

    # --- Smooth steering bonus ---
    if steer <= 5:
        reward += 0.8
    elif steer <= 10:
        reward += 0.3
    else:
        reward *= 0.6  # penalize zigzag

    return float(reward)
