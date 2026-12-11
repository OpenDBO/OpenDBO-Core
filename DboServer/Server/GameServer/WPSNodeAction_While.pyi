# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_While.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_While.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_WHILE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_WHILE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWPSNodeAction_While(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...




# #endif
