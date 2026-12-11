# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_CCBD_wait_user.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_CCBD_wait_user.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_CCBD_WAIT_USER__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_CCBD_WAIT_USER__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWpsNodeAction_CCBD_wait_user(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CheckParameter(self) -> "bool":
        return True



# #endif
