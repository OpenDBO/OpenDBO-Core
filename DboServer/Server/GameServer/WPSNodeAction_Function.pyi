# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Function.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Function.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_FUNCTION__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_FUNCTION__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

class CWPSNodeAction_Function(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...




# #endif
