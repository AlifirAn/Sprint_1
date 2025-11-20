new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

for task in new_tasks:
    if task == 'task_005':
        completed_tasks.append(new_tasks.pop(new_tasks.index('task_005')))

for task in new_tasks:
    if task == 'task_007':
        new_tasks.remove(task)

print(new_tasks[-1])
