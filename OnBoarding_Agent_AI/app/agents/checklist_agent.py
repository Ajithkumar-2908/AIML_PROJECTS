
from app.storage import memory

DEFAULT_TASKS = [
    "Submit HR documents",
    "Complete IT account setup",
    "Review company policies",
    "Attend orientation session"
]

def create_checklist(employee_id: str) -> dict:

    tasks = [{
        "id": index,
        "name": task,
        "completed": False
    }

    for index, task in enumerate(DEFAULT_TASKS, start=1)
    ]

    memory.save_checklist(employee_id, tasks)

    return {
        "employee_id": employee_id,
        "message": "Onboarding checklist created successfully.",
        "tasks": tasks
    }

if __name__ == "__main__":
    result = create_checklist("employee_101")
    print(result)