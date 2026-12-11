# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EscortManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/EscortManager.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_ESCORTMANAGER_H__  (preprocessor? i barely know her)
__INC_DBOG_ESCORTMANAGER_H__ = True


CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CEscortManager:

    # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class SEscortTarget:
        self.hPc: "HOBJECT" = None
        self.charId: "CHARACTERID" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...
    def TickProcess(self, dwTickTime, fMultiple) -> None: ...

    def AddTarget(self, bShared, eEscortType, handle, charId, partyID, byTriggerType, tid, pwResultCode) -> "bool": ...
    def RemoveTarget(self, handle) -> None: ...

    def Clear(self) -> None: ...

    def GetCurrentTarget(self) -> "CCharacter": ...
    def GetTargetCount(self) -> "BYTE": ...
    def GetEscortType(self) -> "eESCORT_TYPE":
        return m_eEscortType
    def GetTargetWithSlot(self, byPos) -> "HOBJECT": ...
    def GetTargetIdWithSlot(self, byPos) -> "CHARACTERID": ...

    def SendEvent(self, byEventType, byTriggerType, dwEventID) -> None: ...

    def IsEscortRun(self) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def RemoveMemberWithSlot(self, byPos) -> None: ...
    def FindTarget(self, handle) -> "BYTE": ...  #return slot


    # private:  (we are all consenting adults here)

    self.m_bShared: "bool" = None

    self.m_eEscortType: "eESCORT_TYPE" = None
    self.m_byEscortTargetCount: "BYTE" = None
    self.m_ahEscortTarget = [None] * 5  # was SEscortTarget[5]
    self.m_byCurrentTargetSlot: "BYTE" = None

    self.m_escortPartyID: "PARTYID" = None

    self.m_byTriggerType: "BYTE" = None
    self.m_tid: "WORD" = None

    self.m_pParent: "CCharacter" = None


# #endif
