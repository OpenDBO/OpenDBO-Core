# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ItemDrop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ItemDrop.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_GAME_ITEMDROP_H__  (preprocessor? i barely know her)
__INC_DBOG_GAME_ITEMDROP_H__ = True

from SpawnObject import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CItemDrop(CSpawnObject):

    # protected:  (we are all consenting adults here)

    def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, eObjType): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetTblidx(self) -> "TBLIDX":
        return m_tblidx
    def GetBattleAttribute(self) -> "BYTE":
        return m_byBattleAttribute
    def GetGrade(self) -> "BYTE":
        return m_byGrade
    def GetRank(self) -> "BYTE":
        return m_byRank
    def SetNeedToIdentify(self, bFlag) -> None:
        m_bNeedToIdentify = bFlag
    def NeedToIdentify(self) -> "bool":
        return m_bNeedToIdentify

    def GenerateRank(self, table, bDungeon, byMobGrade, dwSuperior, dwExcellent, dwRare, dwLegendary) -> None: ...

    def SetTbldat(self, table, bCanUnidentified=True) -> None: ...

    def PickUpItem(self, pPlayer) -> None: ...
    def PickUpZeni(self, pPlayer) -> None: ...

    def RemoveFromGround(self) -> None: ...
    def AddToGround(self, Worldid, pos) -> "bool": ...

    def IsOwnership(self, ch) -> "bool": ...

    def SetZeni(self, zeni) -> None:
        m_dwZeniDrop = zeni
    def GetZeni(self) -> "DWORD":
        return m_dwZeniDrop

    def GenerateOptionSet(self, table, bEnchantAble=False) -> None: ...
    def GetOptionSet(self) -> "sITEM_OPTION_SET":
        return m_sOptionSet

    def GetOwnerID(self) -> "HOBJECT":
        return m_hOwner
    def GetPartyID(self) -> "PARTYID":
        return m_partyID

    def SetLocked(self, bFlag) -> None:
        m_bLocked = bFlag
    def GetLocked(self) -> "DWORD":
        return m_bLocked

    # private:  (we are all consenting adults here)

    #Owner
    self.m_hOwner: "HOBJECT" = None
    self.m_partyID: "PARTYID" = None

    self.m_dwDropTime: "DWORD" = None

    #item drop only
    self.m_tblidx: "TBLIDX" = None
    self.m_byBattleAttribute: "BYTE" = None
    self.m_byGrade: "BYTE" = None
    self.m_byRank: "BYTE" = None
    self.m_bNeedToIdentify: "bool" = None
    self.m_sOptionSet: "sITEM_OPTION_SET" = None

    #zeni drop only
    self.m_dwZeniDrop: "DWORD" = None

    #used for dice
    self.m_bLocked: "bool" = None


    # public:  (we are all consenting adults here)

    def StartDestroyEvent(self) -> None: ...
    def event_DestroyEvent(self) -> None: ...

    def SetOwnership(self, hOwner, partyID) -> None: ...
    def event_Ownership(self) -> None: ...

# #endif
