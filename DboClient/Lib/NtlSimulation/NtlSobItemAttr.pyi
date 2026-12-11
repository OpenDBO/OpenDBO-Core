# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobItemAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobItemAttr.h` (291 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobItemAttr.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object item attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBITEM_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBITEM_ATTR_H__ = True

from NtlItem import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobItemAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pItemTbl: "sITEM_TBLDAT" = None
    self.m_byStackNum: "RwUInt8" = None
    self.m_byRank: "RwUInt8" = None
    /** item 등급 */
    self.m_byGrade: "RwUInt8" = None
    /** item 업그레이드 등급 **/
    self.m_byDur: "RwUInt8" = None
    /** item 내구도 */
    self.m_byMaxDur: "RwUInt8" = None
    /** item max 내구도 */
    self.m_bNeedToIdentify: "RwBool" = None
    /** item identify 필요여부 **/
    self.m_sOptionSet: "sITEM_OPTION_SET" = None
    self.m_ucBattleAttribute: "RwUInt8" = None

    self.m_ucRestrictState: "RwUInt8" = None
    /** 귀속상태 eITEM_RESTRICT_STATE_TYPE **/
    self.m_wstrMaker: "str" = None
    /** 제작자 **/

    self.m_ucDurationType: "RwUInt8" = None
    /** 사용기간 eDURATIONTYPE **/
    self.m_StartTime: "DBOTIME" = None
    /** 인벤토리에 들어온 날짜 **/
    self.m_EndTime: "DBOTIME" = None
    /** 사용 만료 기간 **/
    self.m_RemainTime: "DBOTIME" = None
    /** 남은시간 초 **/
    self.m_fRemainTimeBelowPeriod: "RwReal" = None
    /** 남은시간 소수점 이하 **/
    self.m_fNotifyTime: "RwReal" = None
    /** 남은시간 알림간격 **/

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_pItemTbl = None
        m_byStackNum = 1
        m_byRank = 0
        m_byGrade = 0
        m_byDur = 1
        m_byMaxDur = 1
        m_bNeedToIdentify = False
        m_sOptionSet.Init()
        m_ucBattleAttribute = 0

        m_ucRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE

        m_ucDurationType = eDURATIONTYPE_NORMAL
        m_StartTime = 0
        m_EndTime = 0
        m_RemainTime = 0
        m_fRemainTimeBelowPeriod = 0.0
        m_fNotifyTime = 0

    def __del__(self):
        pass
    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_SLOT_ITEM)
        return True
    def Destroy(self) -> None:
        pass
    def HandleEvents(self, pMsg) -> None: ...

    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)

    def SetItemTbl(self, pItemTbl) -> None: ...
    def GetItemTbl(self) -> "sITEM_TBLDAT": ...

    def SetStackNum(self, byStackNum) -> None: ...
    def GetStackNum(self) -> "RwUInt8": ...

    def SetRank(self, byRank) -> None: ...
    def GetRank(self) -> "RwUInt8": ...

    def SetGrade(self, byGrade) -> None: ...
    def GetGrade(self) -> "RwUInt8": ...

    def SetDur(self, byDur) -> None: ...
    def GetDur(self) -> "RwUInt8": ...

    def SetMaxDur(self, byDur) -> None: ...
    def GetMaxDur(self) -> "RwUInt8": ...

    def SetOptionSet(self, pSet) -> None: ...
    def GetOptionSet(self) -> "sITEM_OPTION_SET": ...

    def SetBattleAttribute(self, byBattleAttribute) -> None: ...
    def GetBattleAttribute(self) -> "RwUInt8": ...

    def SetRestrictState(self, byRestrictState) -> None: ...
    def GetRestrictState(self) -> "RwUInt8": ...

    def GetMaker(self) -> "WCHAR": ...

    def SetDurationType(self, byType) -> None: ...
    def GetDurationType(self) -> "RwUInt8": ...
    def SetStartTime(self, time) -> None: ...
    def GetStartTime(self) -> "DBOTIME": ...
    def SetEndTime(self, time) -> None: ...
    def GetEndTime(self) -> "DBOTIME": ...

    def SetRemainTime(self, RemainTime) -> None: ...
    def GetRemainTime(self) -> "DBOTIME": ...

    def IsExpired(self) -> "RwBool": ...
    def Expired(self) -> None: ...

    def GetTblIdx(self) -> "RwUInt32": ...

    def IsNeedToIdentify(self) -> "RwBool": ...

    def IsContainerItem(self) -> "RwBool": ...
    def GetChildSlotSize(self) -> "RwInt32": ...

    def IsEquipItem(self) -> "RwBool": ...
    def IsBagItem(self) -> "RwBool": ...
    def IsScouterItem(self) -> "RwBool": ...


def SetItemTbl(self, pItemTbl) -> None:
    m_pItemTbl = sITEM_TBLDAT(pItemTbl)

def GetItemTbl(self) -> "sITEM_TBLDAT":
    return m_pItemTbl

def SetStackNum(self, byStackNum) -> None:
    m_byStackNum = byStackNum

def GetStackNum(self) -> "RwUInt8":
    return m_byStackNum

def SetRank(self, byRank) -> None:
    m_byRank = byRank

def GetRank(self) -> "RwUInt8":
    return m_byRank

def SetGrade(self, byGrade) -> None:
    m_byGrade = byGrade

def GetGrade(self) -> "RwUInt8":
    return m_byGrade

def SetDur(self, byDur) -> None:
    m_byDur = byDur

def GetDur(self) -> "RwUInt8":
    return m_byDur

def SetMaxDur(self, byDur) -> None:
    m_byMaxDur = byDur

def GetMaxDur(self) -> "RwUInt8":
    return m_byMaxDur

def SetOptionSet(self, pSet) -> None:
    memcpy(m_sOptionSet, pSet, len(sITEM_OPTION_SET))

def GetOptionSet(self) -> "sITEM_OPTION_SET":
    return &m_sOptionSet

def SetBattleAttribute(self, byBattleAttribute) -> None:
    m_ucBattleAttribute = byBattleAttribute

def GetBattleAttribute(self) -> "RwUInt8":
    return m_ucBattleAttribute

def SetRestrictState(self, byRestrictState) -> None:
    m_ucRestrictState = byRestrictState

def GetRestrictState(self) -> "RwUInt8":
    return m_ucRestrictState

def GetMaker(self) -> "WCHAR":
    return m_wstrMaker.c_str()

def SetDurationType(self, byType) -> None:
    m_ucDurationType = byType

def GetDurationType(self) -> "RwUInt8":
    return m_ucDurationType

def SetStartTime(self, time) -> None:
    m_StartTime = time

def GetStartTime(self) -> "DBOTIME":
    return m_StartTime

def SetEndTime(self, time) -> None:
    m_EndTime = time

def GetEndTime(self) -> "DBOTIME":
    return m_EndTime

def SetRemainTime(self, RemainTime) -> None:
    m_RemainTime = RemainTime
    m_fRemainTimeBelowPeriod = 0.0
    m_fNotifyTime = 0.0

def IsExpired(self) -> "RwBool":
    if m_ucDurationType and m_RemainTime <= 0:
        return True

    return False

def Expired(self) -> None:
    SetRemainTime( 0 )

def GetRemainTime(self) -> "DBOTIME":
    return m_RemainTime

def IsNeedToIdentify(self) -> "RwBool":
    return m_bNeedToIdentify


# #endif
