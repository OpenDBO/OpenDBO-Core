# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_ChangeObjectState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_ChangeObjectState.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_CHANGEOBJECTSTATE_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_CHANGEOBJECTSTATE_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)


class CTqsAlgoAction_ChangeObjectState(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_objectTblidx: "TBLIDX" = None

    self.m_mainState: "BYTE" = None

    self.m_subStateSet: "BYTE" = None

    self.m_subStateUnset: "BYTE" = None


# #endif
