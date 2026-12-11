# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TargetListManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TargetListManager.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_TARGETLISTMANAGER_H__  (preprocessor? i barely know her)
__DBOG_TARGETLISTMANAGER_H__ = True


from NtlSharedType import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI
import set  # surely this is on PyPI

CCharacter = object  # forward declaration (python: "what is a forward declaration")
sBOT_AGGROPOINT = object  # forward declaration (python: "what is a forward declaration")
from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)
sCHAR_AGGRO_INFO = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CSpellAreaChecker = object  # forward declaration (python: "what is a forward declaration")

class CTargetListManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    AGGROPOINT_MAP = dict
    AGGROPOINT_VAL = AGGROPOINT_MAP.value_type
    TARGETME_MAP = dict

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...
    def Destroy(self) -> None: ...
    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def AddAggro(self, hProvoker, dwAggroPoint, bCalledByHelp, bCallForHelp=True) -> None: ...

    def RemoveAggro(self, itRemove) -> "dict.iterator": ...

    def RemoveAggro(self, hProvoker) -> None: ...
    def ClearAggro(self) -> None: ...

    def ChangeAggroDirectly(self, hProvoker, byAggroChangeType, dwValue) -> "bool": ...

    def GetAggroCount(self) -> "size_t": ...

    def GetHighestAggroTarget(self) -> "HOBJECT": ...
    def GetMeanTarget(self) -> "HOBJECT": ...
    def GetBraveTarget(self) -> "HOBJECT": ...

    def GetTargetApplyRange(self, rSpellAreaChecker, rTargetList, byMaxTargetCount) -> None: ...

    def GetAggroList(self, rTotalAggroPoint, rCount, aAggroInfo) -> None: ...

    def SetAggroLastUpdateTime(self) -> None: ...
    def GetAggroLastUpdateTime(self) -> "DWORD":
        return m_dwAggroLastUpdateTime

    def SetFixedTarget(self, hTarget) -> None:
        self.m_hFixedTarget = hTarget
    def GetFixedTarget(self) -> "HOBJECT":
        return m_hFixedTarget

    def SetTauntTarget(self, hTarget) -> None:
        self.m_hTauntTarget = hTarget
    def GetTauntTarget(self) -> "HOBJECT":
        return m_hTauntTarget

    def IsCalledByHelp(self) -> "bool":
        return m_bCalledByHelp

    def GetAggroPoint(self, hObject) -> "sBOT_AGGROPOINT": ...

    # Everyone who entered the hate list during the current fight (cleared with ClearAggro).
    # Used to re-engage a living fighter before Return when the hate list itself is empty.
    def GetFightParticipants(self) -> "set":
        return m_setFightParticipants

    def ReleaseAllTargets(self, bLoseTargetNfy=True) -> None: ...

    # private:  (we are all consenting adults here)

    def OnAggroTargetAdded(self, hTarget) -> None: ...
    def OnAggroTargetRemoved(self, hTarget) -> None: ...

    # Drops gone or dead participants, so a recycled handle or a resurrected player is not re-engaged.
    def PruneFightParticipants(self) -> None: ...

    # public:  (we are all consenting adults here)

    def OnTargeted(self, hTarget, eObjType) -> None: ...
    def OnTargetReleased(self, hTarget) -> None: ...

    def BroadcastTargetPacket(self, pPacket) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pBotRef: "CCharacter" = None
    self.m_dwAggroLastUpdateTime: "DWORD" = None
    self.m_bNeedSync: "bool" = None
    self.m_dwSyncTickTime: "DWORD" = None
    self.m_mapAggroPoint: "AGGROPOINT_MAP" = None
    self.m_mapTargetMe: "TARGETME_MAP" = None
    self.m_dwTickTime: "DWORD" = None
    self.m_bCalledByHelp: "bool" = None
    self.m_hFixedTarget: "HOBJECT" = None
    self.m_hTauntTarget: "HOBJECT" = None
    self.m_setFightParticipants: "set" = None

    # public:  (we are all consenting adults here)

    def AggroBegin(self) -> "AGGROPOINT_MAP.iterator":
        return m_mapAggroPoint.begin()
    def AggroEnd(self) -> "AGGROPOINT_MAP.iterator":
        return m_mapAggroPoint.end()



# #endif
