# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobEventObjectProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobEventObjectProxy.cpp` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobEventObjectProxy import *  # noqa: F403 (it is fine)

# shared

# core
from NtlMath import *  # noqa: F403 (it is fine)

#// presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPlApi import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pPLObject = None
        m_fObjectWidth = 1.0
        m_fObjectHeight = 1.0
        m_fObjectDepth = 1.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, uiCompType) -> "RwBool":
    CNtlSobProxy.Create(uiCompType)

    return True

def Destroy(self, arg1) -> None:
    m_pPLObject = None
    CNtlSobProxy.Destroy()


def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        SobCreateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobGotFocus:
        m_pPLObject.SetAddColor(40, 40, 40)

        if m_pPLObject.GetMilepostID():
            # 클라이언트 레이어의 UI쪽으로 메시지를 쏴서 툴팁 표시
            wstrString = API_GetTableContainer().GetTextAllTable().GetMilePostTable().GetText(m_pPLObject.GetMilepostID())
            CNtlSLEventGenerator.ShowToolTip(True, 0, 0, wstrString.c_str())
    elif pMsg.Id == g_EventSobLostFocus:
        m_pPLObject.SetAddColor(0, 0, 0)

        if m_pPLObject.GetMilepostID():
            # 클라이언트 레이어의 UI쪽으로 메시지를 쏴서 툴팁 제거
            CNtlSLEventGenerator.ShowToolTip(False, 0, 0, L"")

def SobCreateEventHandler(self, pMsg) -> None:
    pSobCreate = SNtlEventSobEventObjectCreate(pMsg.pData)
    m_pPLObject = CNtlPLObject( pSobCreate.pPlEntity )

    m_pPLObject.SetSerialID(m_pSobObj.GetSerialID())

    # width, height, depth
    pBox = m_pPLObject.GetBoundingBox()
    if pBox:
        m_fObjectWidth = pBox.sup.x - pBox.inf.x
        m_fObjectHeight = pBox.sup.y - pBox.inf.y
        m_fObjectDepth = pBox.sup.z - pBox.inf.z

def SetPosition(self, pPos) -> None:
    if m_pPLObject:
        m_pPLObject.SetPosition(pPos)

def SetDirection(self, pDir) -> None:
    if m_pPLObject:
        fAngle = CNtlMath.LineToAngleY(pDir)
        m_pPLObject.SetRotate( 0.0, fAngle, 0.0 )

def SetAngleY(self, fAngle) -> None:
    if m_pPLObject:
        m_pPLObject.SetRotate( 0.0, fAngle, 0.0 )

def GetPLEntityWidth(self) -> "RwReal":
    return m_fObjectWidth


def GetPLEntityHeight(self) -> "RwReal":
    return m_fObjectHeight


def GetPLEntityDepth(self) -> "RwReal":
    return m_fObjectDepth
