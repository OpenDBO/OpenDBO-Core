# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPlayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPlayer.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobPlayer.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 01
# Abstract		: Simulation player object
#
# Desc         :
#

# #ifndef __NTL_SOB_PLAYER_H__  (preprocessor? i barely know her)
__NTL_SOB_PLAYER_H__ = True

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)

# simulation
from NtlSobFeelingActor import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlBuffContainer import *  # noqa: F403 (it is fine)


CNtlSobVehicle = object  # forward declaration (python: "what is a forward declaration")
CNtlInventory = object  # forward declaration (python: "what is a forward declaration")
CNtlBeCharData = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobPlayer(CNtlSobFeelingActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_charID: "CHARACTERID" = None

    self.m_pBeData: "CNtlBeCharData" = None
    /** character behavior data */
    self.m_pEquipInventory: "CNtlInventoryBase" = None
    /** equip inventory */
    self.m_sAspsectState: "sASPECTSTATE" = None  #/< 변신 정보 구조체

    self.m_awszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
    self.m_sDogiData: "sDBO_DOGI_DATA" = None

    # summoned mascot. The mascot object is created in Update and removes itself once
    # m_hMascot no longer points at it, so it is never deleted while the sob manager iterates
    self.m_mascotTblidx: "TBLIDX" = None
    self.m_hMascot: "SERIAL_HANDLE" = None
    self.m_bMascotAppear: "RwBool" = None


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def ServerChangeOut(self) -> None: ...

    def ServerChangeIn(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def CreateFSM(self) -> "CNtlFSMLayer": ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def GetCharID(self) -> "CHARACTERID": ...

    def SetGuildName(self, pwcGuildName) -> None: ...
    def GetGuildName(self) -> "WCHAR": ...

    def SetGuildDogiColorIndex(self, byColorIndex) -> None: ...
    def GetGuildDogiColorIndex(self) -> "RwUInt8": ...

    def SetDojoDogiColorIndex(self, byColorIndex) -> None: ...
    def GetDojoDogiColorIndex(self) -> "RwUInt8": ...

    # 실제로 쓸 수 있는 도복의 색상을 반환한다
    def GetRealDogiColorIndex(self) -> "RwUInt8": ...

    def SetApsectState(self, sAspectState) -> None:
        m_sAspsectState = sAspectState
    def GetAspectState(self) -> "sASPECTSTATE":
        return &m_sAspsectState

    # control data station
    def GetBehaviorData(self) -> None: ...
    def GetEquipInventory(self) -> "CNtlInventoryBase": ...


    def SetCharTitle(self, bInvisibleTitle, titleIdx) -> None: ...

    # mascot
    def SetMascotTblidx(self, mascotTblidx, bAppear) -> None: ...  #/< INVALID_TBLIDX unsummons
    def GetMascotTblidx(self) -> "TBLIDX":
        return m_mascotTblidx
    def GetMascotSerial(self) -> "SERIAL_HANDLE":
        return m_hMascot
    def PlayMascotAction(self, uiAnimKey) -> None: ...

    # protected:  (we are all consenting adults here)

    def UpdateMascot(self) -> None: ...

def GetCharID(self) -> "CHARACTERID":
    return m_charID

def GetGuildName(self) -> "WCHAR":
    return m_awszGuildName

def SetGuildDogiColorIndex(self, byColorIndex) -> None:
    m_sDogiData.byGuildColor = byColorIndex

def GetGuildDogiColorIndex(self) -> "RwUInt8":
    return m_sDogiData.byGuildColor

def SetDojoDogiColorIndex(self, byColorIndex) -> None:
    m_sDogiData.byDojoColor = byColorIndex

def GetDojoDogiColorIndex(self) -> "RwUInt8":
    return m_sDogiData.byDojoColor

def GetRealDogiColorIndex(self) -> "RwUInt8":
    if INVALID_BYTE != m_sDogiData.byDojoColor:
        return m_sDogiData.byDojoColor

    return m_sDogiData.byGuildColor

def GetBehaviorData(self) -> None:
    return void(m_pBeData)

def GetEquipInventory(self) -> "CNtlInventoryBase":
    return m_pEquipInventory


# #endif
