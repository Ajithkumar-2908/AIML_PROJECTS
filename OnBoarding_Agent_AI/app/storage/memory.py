
_checklists = {}

def save_checklist(employee_id: str, tasks: list[dict]) -> list[dict]:
    _checklists[employee_id] = tasks
    return tasks

def get_checklist(employee_id: str) -> list[dict]:
    _checklists.get(employee_id, [])