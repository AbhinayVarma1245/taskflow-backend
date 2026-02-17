ALLOWED_TRANSITIONS = {
    "TODO": ["IN_PROGRESS"],
    "IN_PROGRESS": ["DONE", "BLOCKED"],
    "BLOCKED": ["IN_PROGRESS"],
    "DONE": []
}

class InvalidTransition(Exception):
    pass

class TaskService:

    @staticmethod
    def validate_transition(current, new):
        if new not in ALLOWED_TRANSITIONS.get(current, []):
            raise InvalidTransition(f"Invalid transition from {current} to {new}")
