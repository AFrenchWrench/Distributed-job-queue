from types import FunctionType

from exceptions import DuplicateTask


class TaskRegistry:
    def __init__(self):
        self.tasks: dict[str:FunctionType] = {}

    @staticmethod
    def validate_task_name_type(task_name: str):
        if not isinstance(task_name, str):
            raise TypeError("Task name should be str")

    @staticmethod
    def validate_task_type(task: FunctionType):
        if not isinstance(task, FunctionType):
            raise TypeError("Task should be a callable function")

    def add_task(self, task_name: str, task: FunctionType):
        self.validate_task_name_type(task_name)
        self.validate_task_type(task)

        if task_name in self.tasks.keys():
            raise DuplicateTask(
                f"Task name: {task_name} already exists within this registry."
            )

        self.tasks[task_name] = task

    def update_task(self, task_name: str, task: FunctionType):
        self.validate_task_name_type(task_name)
        self.validate_task_type(task)

        if task_name not in self.tasks.keys():
            raise DuplicateTask(
                f"Task name: {task_name} does not exists within this registry."
            )

        self.tasks[task_name] = task

        self.tasks[task_name] = task

    def delete_task(self, task_name: str):
        self.validate_task_name_type(task_name)

        if task_name not in self.tasks.keys():
            raise DuplicateTask(
                f"Task name: {task_name} does not exists within this registry."
            )

        del self.tasks[task_name]

    def get_task(self, task_name: str) -> FunctionType:
        if task_name not in self.tasks.keys():
            raise DuplicateTask(
                f"Task name: {task_name} does not exists within this registry."
            )

        return self.tasks[task_name]
