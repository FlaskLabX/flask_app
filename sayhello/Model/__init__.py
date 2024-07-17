from .user import User
from .role import Role, Permission
from .message import Message


# 导出所有模型，以便在其他模块中直接使用
__all__ = [
    'User',
    'Role',
    'Permission',
    'Message',
    # ...
]