# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ActorPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/ActorPane.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ActorPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from ActorPane import *  # noqa: F403 (it is fine)


# CActorPane

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        m_pActorHandleItem = None
        m_pActorPositionItem = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetActiveActor(self, uiSerialId) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        if m_pActorHandleItem:
            m_pActorHandleItem.SetHidden(True)
            m_pActorPositionItem.SetHidden(True)
        return

    vPos = pSobObj.GetPosition()

    if m_pActorHandleItem == None:
        m_uiSerialId = uiSerialId
        m_fPosX = vPos.x
        m_fPosY = vPos.y
        m_fPosZ = vPos.z

        return

    m_pActorHandleItem.SetHidden(False)
    m_pActorPositionItem.SetHidden(False)

    m_pHandle.SetNumber((pSobObj.GetSerialID()))
    m_pPosX.SetDouble(vPos.x)
    m_pPosY.SetDouble(vPos.y)
    m_pPosZ.SetDouble(vPos.z)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():



                # CActorPane 메시지 처리기입니다.

                IDC_ACTOR_GRID = 201

                def OnCreate(self, lpCreateStruct) -> "int":
                    if CWnd.OnCreate(lpCreateStruct) == -1:
                        return -1

                    # TODO:  여기에 특수화된 작성 코드를 추가합니다.

                    if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDC_ACTOR_GRID):

                        # spline
                        m_pActorHandleItem = m_PropGrid.AddCategory("Actor Handle")
                        m_pHandle = (m_pActorHandleItem.AddChildItem(CPropertyGridItemNumber(_T("Handle"), 1)))
                        m_pHandle.SetReadOnly(True)
                        m_pActorHandleItem.SetHidden(False)
                        m_pActorHandleItem.Expand()

                        m_pActorPositionItem = m_PropGrid.AddCategory("Actor Position")

                        m_pPosX = (m_pActorPositionItem.AddChildItem(CPropertyGridItemDouble(_T("Coord_X"), 1.0)))
                        m_pPosX.SetReadOnly(True)
                        m_pPosY = (m_pActorPositionItem.AddChildItem(CPropertyGridItemDouble(_T("Coord_Y"), 1.0)))
                        m_pPosY.SetReadOnly(True)
                        m_pPosZ = (m_pActorPositionItem.AddChildItem(CPropertyGridItemDouble(_T("Coord_Z"), 1.0)))
                        m_pPosZ.SetReadOnly(True)
                        m_pActorPositionItem.SetHidden(False)
                        m_pActorPositionItem.Expand()

                        SetActiveActor(m_uiSerialId)

                    return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    CSize sz(0)

    if m_PropGrid.GetSafeHwnd():
        m_PropGrid.MoveWindow(0, sz.cy, cx, cy - sz.cy)
