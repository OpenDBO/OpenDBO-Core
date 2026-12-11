# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EndCondition_TargetFixAttack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/EndCondition_TargetFixAttack.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTENDCONDITION_TARGETFIXATTACK_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTENDCONDITION_TARGETFIXATTACK_H__ = True

from EndCondition import *  # noqa: F403 (it is fine)
from SPSNodeAction_TargetFixAttack import *  # noqa: F403 (it is fine)

class CEndCondition_TargetFixAttack(CEndCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, hTarget, eObjType, eEndType, fEndValue_Percent_Target_LP): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    def OnExit(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_hTarget: "HOBJECT" = None
    self.m_dwTime: "DWORD" = None
    self.m_eObjType: "eOBJTYPE" = None
    self.m_eEndType: "CSPSNodeAction_TargetFixAttack.eENDTYPE" = None
    self.m_fEndValue_Percent_Target_LP: "float" = None


# #endif
