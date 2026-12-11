# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/trade.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/trade.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TRADE_MANAGER__  (preprocessor? i barely know her)
__SERVER_TRADE_MANAGER__ = True

from NtlItem import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)


CPlayer = object  # forward declaration (python: "what is a forward declaration")
CItem = object  # forward declaration (python: "what is a forward declaration")

class eTRADE_STATE(IntEnum):
    eTRADE_STATE_NONE = auto()
    eTRADE_STATE_WAIT_FOR_ACCEPT = auto()
    eTRADE_STATE_TRADING = auto()
    eTRADE_STATE_FINISHING_TRADE = auto()


class CTrade:

    # public:  (we are all consenting adults here)

    def __init__(self, owner): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetTradeState(self) -> "BYTE":
        return m_byTradeState

    def GetStartTick(self) -> "DWORD":
        return m_dwStartTick

    def GetOwner(self) -> "CPlayer":
        return m_pOwner

    def SetCompany(self, company) -> None:
        m_pCompany = company
    def GetCompany(self) -> "CTrade":
        return m_pCompany

    def SetState(self, byState) -> None:
        m_byTradeState = byState

    def IsReady(self) -> "bool":
        return m_bIsReady
    def SetReady(self, b) -> None:
        m_bIsReady = b

    def GetItemCount(self) -> "BYTE":
        return p_ItemData.size()

    def IsBlocked(self) -> "bool":
        return m_dwBlockTime >= GetTickCount()

    def SetOtherFreeSlotCount(self, byCount) -> None:
        m_byOtherFreeSlotCount = byCount
    def GetOtherFreeSlotCount(self) -> "BYTE":
        return m_byOtherFreeSlotCount

    # private:  (we are all consenting adults here)

    self.m_byTradeState: "BYTE" = None  #eTRADE_STATE
    self.m_dwStartTick: "DWORD" = None
    self.m_dwPacketCount: "DWORD" = None
    self.m_bIsReady: "bool" = None

    self.m_dwZeni: "DWORD" = None

    MAPITEMDATA = dict
    self.p_ItemData: "MAPITEMDATA" = None


    self.m_pCompany: "CTrade" = None

    self.m_pOwner: "CPlayer" = None

    self.m_dwBlockTime: "DWORD" = None

    self.m_byOtherFreeSlotCount: "BYTE" = None


    # public:  (we are all consenting adults here)

    def AddItem(self, item, byCount) -> None: ...
    def DelItem(self, hHandle) -> None: ...
    def FindItem(self, hHandle) -> "CItem": ...

    def GetZeni(self) -> "DWORD":
        return m_dwZeni
    def UpdateZeni(self, zeni) -> None: ...

    def ModifyItem(self, hHandle, byCount) -> None: ...

    def Trade(self) -> None: ...



class CTradeManager(CNtlSingleton<CTradeManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_dwTradeCount: "DWORD" = None

    TSETTRADE = set
    self.m_set_Trade: "TSETTRADE" = None

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwCurTick) -> None: ...

    def StartTrade(self, requestor, target) -> None: ...
    def DestroyTrade(self, trade) -> None: ...

    def TradeEnd(self, trade) -> None: ...

    def EndTradeByTimeOut(self, trade) -> None: ...

    def FinishTrade(self, trade) -> "bool": ...

GetTradeManager = lambda : CTradeManager.GetInstance()
g_pTradeManager = GetTradeManager()

# #endif
