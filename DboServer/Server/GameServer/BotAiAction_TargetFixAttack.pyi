# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_TargetFixAttack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_TargetFixAttack.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_TARGETFIXATTACK_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_TARGETFIXATTACK_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)
from SPSNodeAction_TargetFixAttack import *  # noqa: F403 (it is fine)

class CBotAiAction_TargetFixAttack(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_scriptnodeID: "DWORD" = None
    self.m_eObjType: "eOBJTYPE" = None
    self.m_tblidxBot: "TBLIDX" = None
    self.m_fScanRange: "float" = None
    self.m_fEndValue_Percent_Target_LP: "float" = None
    self.m_eEndType: "CSPSNodeAction_TargetFixAttack.eENDTYPE" = None
    self.m_dwTime: "DWORD" = None
    self.m_hTarget: "HOBJECT" = None


# #endif
