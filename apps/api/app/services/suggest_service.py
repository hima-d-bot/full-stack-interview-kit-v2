from ..utils.ops_counter import ops_counter

def get_suggestions(query: str, all_tasks: list):
    suggestions = []
    # BUG #7: O(n^2) nested loops in suggestion algorithm
    # Inefficiently checking every task against every other task for some reason
    for task in all_tasks:
        ops_counter.increment('suggestion_check')
        for other_task in all_tasks:
            ops_counter.increment('inner_loop_check')
            if query.lower() in task['title'].lower() and task['id'] not in [s['id'] for s in suggestions]:
                suggestions.append(task)
                break
    return suggestions[:5]
