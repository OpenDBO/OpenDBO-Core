# -*- coding: utf-8 -*-
"""
DboClient/Client/DropItemInfoGuiList.py

Python module, lovingly hand-ported from `DboClient/Client/DropItemInfoGuiList.cpp` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DropItemInfoGuiList import *  # noqa: F403 (it is fine)


from DropItemInfoGui import *  # noqa: F403 (it is fine)

from DBoEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)

from NtlSobManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Init(self) -> "VOID":
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CDropItemInfoGuiList::Create")

    # DropItemInfo
    m_pMainDropItemInfoGui = NTL_NEW CDropItemInfoGui("DropItemInfoGui")
    if not m_pMainDropItemInfoGui.Create():
        m_pMainDropItemInfoGui.Destroy()
        NTL_DELETE(m_pMainDropItemInfoGui)

    LinkMsg(g_EventSobCreateDropItemInfo)
    LinkMsg(g_EventCharObjDelete)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CDropItemInfoGuiList::Destroy")

    m_pMainDropItemInfoGui.Destroy()
    NTL_DELETE(m_pMainDropItemInfoGui)

    for elem in m_ListDropItemGui:
        elem.Destroy()
        NTL_DELETE(elem)

    m_ListDropItemGui.clear()

    UnLinkMsg(g_EventSobCreateDropItemInfo)
    UnLinkMsg(g_EventCharObjDelete)

    NTL_RETURNVOID()


def HandleEvents(self, msg) -> "VOID":

    isOptionsShowAllItemsEnabled = CNtlPLGlobal.m_bItemDropDisplay

    if msg.Id == g_EventSobCreateDropItemInfo:
        pData = SNtlEventSobDropItemInfoCreate(msg.pData)
        m_pDropItemInfoGui = NTL_NEW CDropItemInfoGui(pData.hSerialId, "DropItemInfoGui")

        if not m_pDropItemInfoGui.Create():
            m_pDropItemInfoGui.Destroy()
            NTL_DELETE(m_pDropItemInfoGui)

        m_ListDropItemGui.emplace(m_pDropItemInfoGui)
    elif msg.Id == g_EventCharObjDelete:
        pData = SNtlEventSobDelete(msg.pData)

        if pData.hSerialId == INVALID_SERIAL_ID:
            return

        for elem in m_ListDropItemGui:

            if elem.m_uiDropItemSerial == pData.hSerialId:

                #remove from list
                m_ListDropItemGui.erase(elem)
                elem.HandleEvents(msg)

                #then destroy
                elem.Destroy()
                NTL_DELETE(elem)
                break
