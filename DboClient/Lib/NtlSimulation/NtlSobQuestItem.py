# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobQuestItem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobQuestItem.cpp` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobQuestItem import *  # noqa: F403 (it is fine)

# shared
from QuestItemTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from NtlSobQuestItemIcon import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_uiSlotIdx = -1

        m_pIcon = NTL_NEW CNtlSobQuestItemIcon
        m_pIcon.SetSobObj(self)

def __del__(self):
    # icon destroy
    if m_pIcon:
        m_pIcon.Destroy()

        NTL_DELETE( m_pIcon )

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobQuestItem::Create")

    if not CNtlSob.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_SLOT_QUESTITEM)

    m_pIcon.Create()
    m_pIcon.PostCreate()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobQuestItem::Destroy")

    # icon destroy
    if m_pIcon:
        m_pIcon.Destroy()

        NTL_DELETE( m_pIcon )

    CNtlSob.Destroy()

    NTL_RETURNVOID()


def Update(self, fElapsed) -> None:
    if m_pIcon:
        m_pIcon.Update(fElapsed)

def CreateEventHandler(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # SNtlEventSobItemCreate *pSobItemCreate = reinterpret_cast<SNtlEventSobItemCreate*>(pMsg.pData);
    # CNtlSobQuestItemAttr *pItemAttr = reinterpret_cast<CNtlSobQuestItemAttr*>( GetSobAttr() );
    #
    # // 현재 아이템이 Child Slot을 가지는 아이템이면
    # if(pItemAttr->IsContainerItem())
    # AllocateChild(pItemAttr->GetChildSlotSize());
    #
    # RwUInt8 byPlace = pSobItemCreate->byPlace;
    #
    # if(byPlace == CONTAINER_TYPE_BAGSLOT)
    # {
    # SetItemPosition(SIP_BAG);
    # SetItemSlotIdx(pSobItemCreate->bySlotIdx);
    # }
    # else if(byPlace == CONTAINER_TYPE_BAG1 || byPlace == CONTAINER_TYPE_BAG2 || byPlace == CONTAINER_TYPE_BAG3 || byPlace == CONTAINER_TYPE_BAG4 || byPlace == CONTAINER_TYPE_BAG5)
    # {
    # SetItemPosition(SIP_BAG_CHILD);
    # SetItemSlotIdx(pSobItemCreate->bySlotIdx);
    # CNtlSobQuestItem *pParentSobItem = reinterpret_cast<CNtlSobQuestItem*>( pSobItemCreate->pParentSobObj );
    # NTL_ASSERT(pParentSobItem, "CNtlSobQuestItem::CreateEventHandler is item bag child type");
    # pParentSobItem->SetChildSerial(pSobItemCreate->bySlotIdx, GetSerialID());
    # SetParentItemSerial(pParentSobItem->GetSerialID());
    # }
    # else if(byPlace == CONTAINER_TYPE_EQUIP)
    # {
    # SetItemPosition(SIP_EQUIP);
    # SetItemSlotIdx(pSobItemCreate->bySlotIdx);
    # }
    # else if(byPlace == CONTAINER_TYPE_SCOUT)
    # {
    # SetItemPosition(SIP_SCOUT_CHILD);
    # SetItemSlotIdx(pSobItemCreate->bySlotIdx);
    # CNtlSobQuestItem *pParentSobItem = reinterpret_cast<CNtlSobQuestItem*>( pSobItemCreate->pParentSobObj );
    # NTL_ASSERT(pParentSobItem, "CNtlSobQuestItem::CreateEventHandler is item scouter child type");
    # pParentSobItem->SetChildSerial(pSobItemCreate->bySlotIdx, GetSerialID());
    # SetParentItemSerial(pParentSobItem->GetSerialID());
    # }
    # else
    # {
    # NTL_ASSERTFAIL("CNtlSobQuestItem::CreateEventHandler : item place not invalid" << pSobItemCreate->byPlace);
    # }


def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobQuestItem::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        # item attribute events.
        GetSobAttr().HandleEvents(pMsg)

        # item create event handler.
        CreateEventHandler(pMsg)

        # item icon events.
        m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobQuestItemUpdate:
        # item attribute events.
        GetSobAttr().HandleEvents(pMsg)

    NTL_RETURNVOID()

def IsDragAndDropPossible(self) -> "RwBool":
    return True

def IsUsePossible(self) -> "RwBool":
    return False

def GetIcon(self) -> "CNtlSobIcon":
    return m_pIcon
