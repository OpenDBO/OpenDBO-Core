# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/HlsSlotMachine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/HlsSlotMachine.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_HLS_SLOT_MACHINE_MANAGER__  (preprocessor? i barely know her)
__SERVER_HLS_SLOT_MACHINE_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from HlsSlotMachineItemTable import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

CPlayer = object  # forward declaration (python: "what is a forward declaration")
sHLS_ITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sHLS_SLOT_MACHINE_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sHLS_SLOT_ITEM:
    self.wCountLeft: "WORD" = None
    self.byRank: "BYTE" = None  #top 10
    self.fPercent: "float" = None
    self.pHlsItem: "sHLS_ITEM_TBLDAT" = None
    self.pSlotItem: "sHLS_SLOT_MACHINE_ITEM_TBLDAT" = None

@dataclass  # was a struct
class sHLS_SLOT_WINNER_INFO:
    self.wszPlayer = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.wWinCount: "WORD" = None
    self.nExtractTime: "DBOTIME" = None
    self.winnerIndex: "QWORD" = None
    self.byRank: "UINT" = None

@dataclass  # was a struct
class sSLOT_MACHINE:
    self.pTbldat: "sHLS_SLOT_MACHINE_TBLDAT" = None
    self.wMaxCapsule: "WORD" = None
    self.wCurrentCapsule: "WORD" = None

class CHlsSlotMachine(CNtlSingleton<CHlsSlotMachine>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def GetSlotItems(self, slotIdx, pVec) -> None: ...

    def SetWaguItemCount(self, slotIdx, Count, tblidx) -> None: ...

    def AddWinner(self, slotId, itemTblidx, pPlayer) -> None: ...

    def GetWinnerInfo(self, wSlot, pPlayer) -> None: ...

    def LoadSlotMachines(self, pPlayer, byType) -> None: ...

    def GetSlotMachine(self, tblidx) -> "sSLOT_MACHINE": ...

    def DebugDumpSlotMachines(self, requestedIdx) -> None: ...

    # this singleton's machine/item state is shared across every IOCP worker
    # thread; callers that need to make several calls appear atomic (e.g. a
    # GetSlotMachine + GetSlotItems + ... + Init sequence spanning a single
    # extract request) must hold this for the whole sequence, since Init()
    # deletes and rebuilds the very objects other threads may be mid-read on
    def GetMutex(self) -> "CNtlMutex":
        return &m_mutex

    # private:  (we are all consenting adults here)

    self.m_mutex: "CNtlMutex" = None

    SLOTMACHINEGROUP = std.multimap<TBLIDX, sHLS_SLOT_ITEM>
    SLOTMACHINEGROUP_IT = SLOTMACHINEGROUP.iterator
    SLOTMACHINEGROUP_VAL = SLOTMACHINEGROUP.value_type

    self.m_slotMachineGroup: "SLOTMACHINEGROUP" = None

    dict m_mapWinnerIndex
    dict m_mapSlotWinnerInfo

    dict m_mapSlotMachine

GetHlsSlotMachine = lambda : CHlsSlotMachine.GetInstance()
g_pHlsSlotMachine = GetHlsSlotMachine()

# #endif
