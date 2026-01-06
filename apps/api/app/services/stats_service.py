from ..utils.ops_counter import ops_counter

def calculate_stats(tasks: list):
    stats = {"open": 0, "in_progress": 0, "done": 0}
    # BUG #8: Repeated toLowerCase() calls inside loops
    # Instead of normalizing once, it normalizes in every iteration
    for task in tasks:
        ops_counter.increment('stat_process')
        if task['status'].lower() == "open".lower():
            stats["open"] += 1
        elif task['status'].lower() == "in_progress".lower():
            stats["in_progress"] += 1
        elif task['status'].lower() == "done".lower():
            stats["done"] += 1
    return stats
