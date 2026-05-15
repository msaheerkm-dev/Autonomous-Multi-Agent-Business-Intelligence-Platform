workflow_store = {}


def save_status(task_id, status):

    workflow_store[task_id] = status


def get_status(task_id):

    return workflow_store.get(task_id, "unknown")