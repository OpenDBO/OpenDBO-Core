# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_SendEventToTs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_SendEventToTs.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_SENDEVENTTOTS_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_SENDEVENTTOTS_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_SendEventToTs(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_byTriggerType: "BYTE" = None

    self.m_eApplyType: "eSSD_TSEVENT_APPLY_TYPE" = None

    self.m_byTargetType: "BYTE" = None

    self.m_targetTblidx: "TBLIDX" = None

    self.m_vLoc: "CNtlVector" = None

    self.m_fRadius: "float" = None

    self.m_teId: "int" = None



# #endif
