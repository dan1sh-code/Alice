"""Task execution and management modules"""

from .task_executor import TaskExecutor
from .integrations import ExternalIntegration

__all__ = ['TaskExecutor', 'ExternalIntegration']