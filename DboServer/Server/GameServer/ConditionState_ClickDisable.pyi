# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_ClickDisable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_ClickDisable.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_CLICKDISABLE__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_CLICKDISABLE__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_ClickDisable(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)



    # private:  (we are all consenting adults here)



# #endif
