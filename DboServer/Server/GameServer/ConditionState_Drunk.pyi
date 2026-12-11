# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Drunk.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Drunk.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_DRUNK__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_DRUNK__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_Drunk(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnExit(self) -> None: ...

    # private:  (we are all consenting adults here)



# #endif
