"""Task execution engine"""

from typing import Dict, Callable, Any, Optional
import asyncio

class TaskExecutor:
    """Execute registered tasks and commands"""
    
    def __init__(self):
        """Initialize task executor"""
        self.tasks: Dict[str, Callable] = {}
        self.async_tasks: Dict[str, Callable] = {}
    
    def register_task(self, name: str, func: Callable, async_mode: bool = False):
        """Register a task function"""
        if async_mode:
            self.async_tasks[name] = func
        else:
            self.tasks[name] = func
    
    def unregister_task(self, name: str) -> bool:
        """Unregister a task"""
        if name in self.tasks:
            del self.tasks[name]
            return True
        if name in self.async_tasks:
            del self.async_tasks[name]
            return True
        return False
    
    def execute(self, task_name: str, **kwargs) -> Any:
        """Execute a registered task"""
        if task_name in self.tasks:
            try:
                return self.tasks[task_name](**kwargs)
            except Exception as e:
                return f"Error executing task: {str(e)}"
        
        if task_name in self.async_tasks:
            try:
                loop = asyncio.get_event_loop()
                return loop.run_until_complete(self.async_tasks[task_name](**kwargs))
            except Exception as e:
                return f"Error executing async task: {str(e)}"
        
        return f"Task '{task_name}' not found"
    
    async def execute_async(self, task_name: str, **kwargs) -> Any:
        """Execute an async task"""
        if task_name in self.async_tasks:
            try:
                return await self.async_tasks[task_name](**kwargs)
            except Exception as e:
                return f"Error executing async task: {str(e)}"
        
        return f"Async task '{task_name}' not found"
    
    def list_tasks(self) -> Dict[str, str]:
        """List all registered tasks"""
        tasks_list = {
            "sync_tasks": list(self.tasks.keys()),
            "async_tasks": list(self.async_tasks.keys())
        }
        return tasks_list
    
    def has_task(self, task_name: str) -> bool:
        """Check if task is registered"""
        return task_name in self.tasks or task_name in self.async_tasks