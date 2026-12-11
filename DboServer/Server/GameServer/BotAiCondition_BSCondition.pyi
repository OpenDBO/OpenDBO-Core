# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_BSCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_BSCondition.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_BS_CONDITION_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_BS_CONDITION_H__ = True


from BotAiBattleSceneCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_BSCondition(CBotAiBattleSceneCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    def SetScript(self, tblidxBattleScript, dwNodeIndex, ePlayType) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_tblidxBattleScript: "TBLIDX" = None
    self.m_dwNodeIndex: "DWORD" = None
    self.m_ePlayType: "eSPS_BS_PLAY_TYPE" = None
    self.m_dwPreCoolTime: "DWORD" = None
    self.m_dwCoolTime: "DWORD" = None
    self.m_dwBSFlowNodeIndex: "DWORD" = None
    self.m_dwCheckPreCoolTime: "DWORD" = None
    self.m_dwCheckCoolTime: "DWORD" = None
    self.m_dwPlayCount: "DWORD" = None


# #endif
