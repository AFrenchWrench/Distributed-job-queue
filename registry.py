from collections.abc import Callable
from inspect import iscoroutinefunction

from exceptions import DuplicateTask, TaskDoesNotExist


class TaskRegistry:
    def __init__(self):
        self._tasks: dict[str, Callable] = {}

    @staticmethod
    def validate_task_name_type(task_name: str):
        if not isinstance(task_name, str):
            raise TypeError("Task name should be str")

    @staticmethod
    def validate_task_type(task: Callable):
        if not isinstance(task, Callable):
            raise TypeError("Task should be a callable")

    def add_task(self, task_name: str, task: Callable):
        self.validate_task_name_type(task_name)
        self.validate_task_type(task)

        if task_name in self._tasks:
            raise DuplicateTask(
                f"Task name: {task_name} already exists within this registry."
            )

        self._tasks[task_name] = task

    def update_task(self, task_name: str, task: Callable):
        self.validate_task_name_type(task_name)
        self.validate_task_type(task)

        if task_name not in self._tasks:
            raise TaskDoesNotExist(
                f"Task name: {task_name} does not exists within this registry."
            )

        self._tasks[task_name] = task

    def delete_task(self, task_name: str):
        self.validate_task_name_type(task_name)

        if task_name not in self._tasks:
            raise TaskDoesNotExist(
                f"Task name: {task_name} does not exists within this registry."
            )

        del self._tasks[task_name]

    def get_task(self, task_name: str):
        self.validate_task_name_type(task_name)

        if task_name not in self._tasks:
            raise TaskDoesNotExist(
                f"Task name: {task_name} does not exists within this registry."
            )

        task = self._tasks[task_name]
        is_async = iscoroutinefunction(task)

        return task, is_async
