# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxyEquip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxyEquip.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlItem import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlSubWeaponController = object  # forward declaration (python: "what is a forward declaration")

sEmblemFactor = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class SEquipItem:
    self.uiItemTblId: "RwUInt32" = None
    self.byGrade: "RwUInt8" = None
    self.pPLItem: "CNtlPLItem" = None
    self.bCharacterAdd: "RwUInt8" = None
    self.bReCreate: "RwBool" = None

class CNtlSobCharEquipProxy:
    # private:  (we are all consenting adults here)

    class AnonymousEnum2611(IntEnum):
        EMaxStorageWeapon = 2

    @dataclass  # was a struct
    class _SStorageEquipItem:
        self.bySlotIdx: "RwUInt8" = None
        self.uiItemTblId: "RwUInt32" = None
        self.byGrade: "RwUInt8" = None
        self.pPLItem: "CNtlPLItem" = None

    self.m_bUIRender: "RwBool" = None
    self.m_pSobObj: "CNtlSob" = None
    self.m_pPLCharacter: "CNtlPLCharacter" = None
    /** character resource */
    self.m_arrSlotItem = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was SEquipItem[NTL_MAX_EQUIP_ITEM_SLOT]
    self.m_bSunWeaponReCreate: "RwBool" = None
    self.m_pSubWeaponController: "CNtlSubWeaponController" = None
    /** gem 과 같이 sub weapon control이 필요한 경우 */

    self.m_bActiveSubWeapon: "RwBool" = None
    self.m_byStorageWeaponNum: "RwUInt8" = None
    /** sub weapon 을 사용하면서 보관중인 main weapon 갯수 */
    self.m_sStorageWeapon = [None] * EMaxStorageWeapon  # was SStorageEquipItem[EMaxStorageWeapon]
    /** sub weapon 을 사용하면서 보관할 main weapon buffer */

    self.m_bVisible: "RwBool" = None
    self.m_bResLoaded: "RwBool" = None
    self.m_bResLoadComplete: "RwBool" = None
    self.m_byAlpha: "RwUInt8" = None
    self.m_byRed: "RwUInt8" = None
    self.m_byGreen: "RwUInt8" = None
    self.m_byBlue: "RwUInt8" = None

    # guild emblem
    self.m_pEmblemFactor: "sEmblemFactor" = None
    self.m_pTexEmblem: "RwTexture" = None

    # private:  (we are all consenting adults here)

    def CreatePLItem(self, bySlotIdx, pModelName, uiSerialId, byUpgrade) -> "CNtlPLItem": ...
    def DeleteAllItem(self) -> None: ...

    def MakeItemModelName(self, strModelName, byModeNameRule, slotId) -> None: ...
    def MakeItemModelName(self, strModelName, byRace, byGender, bySkinColor, isAdult, byModeNameRule, slotId) -> None: ...

    def StorageMainWeapon(self) -> None: ...
    def RestoreMainWeapon(self) -> None: ...

    def ProcNotAttachSubWeapon(self, pPLItem) -> None: ...

    def UpdateResourceLoadCheck(self, fElapsed) -> None: ...

    def SetAnimationCostumeItem(self, pItem) -> None: ...  #/< 코스튬 아이템에 애니메이션을 세팅한다 (등뒤에지는 특수한 아이템들의 애니메이션)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    self.operator = (CNtlSobCharEquipProxy& EquipProxy)
    def __del__(self): ...

    def SetData(self, pSobObj, pPLCharacter, bUIRender) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def NotifyOwnerStateEnter(self, uiStateId) -> None: ...
    def NotifyOwnerStateExit(self, uiOldState, uiNewState) -> None: ...

    #-------------------------------------------------------------------------------
    # event handler
    #-------------------------------------------------------------------------------
    def SobEquipCreateEventHandler(self, pMsg) -> None: ...
    def SobEquipChangeEventHandler(self, pMsg) -> None: ...
    def SobSubWeaponActiveEventHandler(self, pMsg) -> None: ...
    def SobSubWeaponDeActiveEventHandler(self, pMsg) -> None: ...

    #////////////////////////////////////////////////////////////////////////

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    def SetVisible(self, bVisible) -> None: ...
    def SetVisible(self, bVisible, bySlotIdx) -> None: ...
    def SetAlpha(self, byAlpha) -> None: ...
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetPicking(self, bPicking) -> None: ...
    def GetWeaponBonePosition(self, pBoneName) -> "RwV3d": ...
    def GetSubWeaponBonePosition(self, pBoneName) -> "RwV3d": ...

    def DetachConvertClassEquipItem(self) -> None: ...
    def AttachConvertClassEquipItem(self, pPLCharacter) -> None: ...

    def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None: ...

    def CreateEquipItem(self, uiTblId, bySlotIdx, byGrade) -> None: ...
    def DeleteEquipItem(self, bySlotIdx) -> None: ...

    def GetEquipItem(self, iSlotIdx) -> "SEquipItem": ...
    def GetSubWeaponController(self) -> "CNtlSubWeaponController": ...
    def GetStorageWeaponNum(self) -> "RwUInt8": ...
    def GetStorageWeaponItem(self, iSlotIdx) -> "SStorageEquipItem": ...
    def GetActiveSubWeapon(self) -> "RwBool": ...

    def ResourceLoadComplete(self, bVisible) -> None: ...
    def IsResourceLoadComplete(self) -> "RwBool": ...
    def IsResourceLoaded(self) -> "RwBool": ...
