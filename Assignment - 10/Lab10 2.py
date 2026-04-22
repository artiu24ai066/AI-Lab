def goal_test(state):
    return state[1] == 'Clean' and state[2] == 'Clean'

def actions(state):
    return ['Clean', 'Move']

def result(state, action):
    location, A, B = state
    outcomes = []
    if action == 'Clean':
        if location == 'A':
            if A == 'Dirty':
                outcomes.append(('A', 'Clean', B))   # normal clean
                outcomes.append(('A', 'Clean', 'Clean'))    # sometimes cleans adjacent tile also
            else:
                outcomes.append(('A', 'Dirty', B))   # cleaning clean tile may add dirt
        else:
            if B == 'Dirty':
                outcomes.append(('B', A, 'Clean'))
                outcomes.append(('B', 'Clean', 'Clean'))
            else:
                outcomes.append(('B', A, 'Dirty'))

    elif action == 'Move':
        if location == 'A':
            outcomes.append(('B', A, B))
        else:
            outcomes.append(('A', A, B))

    return outcomes


# AND-OR Graph Search
def and_or_search(state, path):
    if goal_test(state):
        return []

    if state in path:
        return None

    for action in actions(state):
        all_plans = []
        success = True

        for outcome in result(state, action):
            subplan = and_or_search(outcome, path + [state])
            if subplan is None:
                success = False
                break
            all_plans.append(subplan)

        if success:
            return [action, all_plans]
    return None

initial_state = ('A', 'Clean', 'Dirty')

plan = and_or_search(initial_state, [])

print("Final Plan:")
print(plan)
