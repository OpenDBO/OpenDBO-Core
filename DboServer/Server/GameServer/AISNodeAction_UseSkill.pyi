# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_UseSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_UseSkill.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_USESKILL__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_USESKILL__ = True


from SPSNodeAction_SkillUse import *  # noqa: F403 (it is fine)


class CAISNodeAction_UseSkill(CSPSNodeAction_SkillUse):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...





# #endif
