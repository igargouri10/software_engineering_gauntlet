def _to_minutes(time_str):
    hours, minutes = map(int, time_str.split(":"))
    return hours * 60 + minutes


def _to_time_str(total_minutes):
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours:02d}:{minutes:02d}"


def find_earliest_available_slot(booked_slots, work_start, work_end, duration_minutes):
    work_start_min = _to_minutes(work_start)
    work_end_min = _to_minutes(work_end)

    if duration_minutes <= 0 or work_start_min >= work_end_min:
        return None

    intervals = []
    for start, end in booked_slots:
        start_min = _to_minutes(start)
        end_min = _to_minutes(end)

        start_min = max(start_min, work_start_min)
        end_min = min(end_min, work_end_min)

        if start_min < end_min:
            intervals.append((start_min, end_min))

    intervals.sort()

    merged = []
    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    current = work_start_min

    for start, end in merged:
        if start - current >= duration_minutes:
            return (_to_time_str(current), _to_time_str(current + duration_minutes))
        current = max(current, end)

    if work_end_min - current >= duration_minutes:
        return (_to_time_str(current), _to_time_str(current + duration_minutes))

    return None