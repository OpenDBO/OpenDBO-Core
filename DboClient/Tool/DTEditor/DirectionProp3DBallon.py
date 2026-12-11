# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionProp3DBallon.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionProp3DBallon.cpp` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirectionProp3DBallon.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from DirectionProp3DBallon import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLCENode import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eGridItemID(IntEnum):
        GRID_ITEM_EFFECT_NAME = auto()
        GRID_ITEM_POSITION_BUTTON = auto()


def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pCurBallonEffectData(NULL)
        ,m_bWaitOffsetClick(False)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_SHOWWINDOW():
                def ON_REGISTERED_MESSAGE(arg0, arg1):
                    def END_MESSAGE_MAP():



                        # CDirectionProp3DBallon 메시지 처리기입니다.



                        def OnCreate(self, lpCreateStruct) -> "int":
                            if CWnd.OnCreate(lpCreateStruct) == -1:
                                return -1

                            # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                            if m_pGrid.Create(CRect(0, 0, 0, 0), self, IDS_STRING_BALLON):
                                strTemp: "CString" = None


                                # Direction type
                                m_pGridCategory = m_pGrid.AddCategory("Direction Type")

                                strTemp.LoadString(IDS_STRING_3D_BALLON)
                                m_pGridItemDirectionType = (m_pGridCategory.AddChildItem(CPropertyGridItem(_T("Type"), _T("3D Ballon"))))
                                m_pGridItemDirectionType.SetReadOnly(True)

                                # Ballon Effect name
                                m_pGridCategory.Expand()
                                m_pGridCategory = m_pGrid.AddCategory("3D Ballon Effect Name")

                                m_pGridItemEffectName = m_pGridCategory.AddChildItem(CPropertyGridItem(_T("Effect name"), _T("")))
                                m_pGridItemEffectName.SetID(GRID_ITEM_EFFECT_NAME)

                                # Offset
                                m_pGridCategory.Expand()
                                m_pGridCategory = m_pGrid.AddCategory("Offset")

                                m_pGridItemOffsetButton = m_pGridCategory.AddChildItem(CCustomItemButton(_T("Offset"), True, True))
                                m_pGridItemOffsetButton.SetID(GRID_ITEM_POSITION_BUTTON)

                                m_pGridItemPositionX = m_pGridCategory.AddChildItem(CPropertyGridItemDouble(_T("X"), 0.))
                                m_pGridItemPositionY = m_pGridCategory.AddChildItem(CPropertyGridItemDouble(_T("Y"), 0.))
                                m_pGridItemPositionZ = m_pGridCategory.AddChildItem(CPropertyGridItemDouble(_T("Z"), 0.))

                                m_pGridItemPositionX.SetReadOnly(True)
                                m_pGridItemPositionY.SetReadOnly(True)
                                m_pGridItemPositionZ.SetReadOnly(True)

                            return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    CSize sz(0)

    if m_pGrid.GetSafeHwnd():
        m_pGrid.MoveWindow(0, sz.cy, cx, cy - sz.cy)

def OnShowWindow(self, bShow, nStatus) -> None:
    CWnd.OnShowWindow(bShow, nStatus)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if bShow:
        m_bWaitOffsetClick = False

def SetProperty(self, pNode) -> None:
    m_pCurBallonEffectData = pNode

    vPos = m_pCurBallonEffectData.GetPosition()

    m_pGridItemEffectName.SetValue( (m_pCurBallonEffectData.GetEffectName().c_str()) )

    m_pGridItemPositionX.SetDouble( vPos.x )
    m_pGridItemPositionY.SetDouble( vPos.y )
    m_pGridItemPositionZ.SetDouble( vPos.z )

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if not m_pCurBallonEffectData:
        return 0

    if lParam != 0:
        pItem = lParam

        match pItem.GetID():
            case GRID_ITEM_EFFECT_NAME:
                m_pCurBallonEffectData.SetEffectName( m_pGridItemEffectName.GetValue() )
                break
            case GRID_ITEM_POSITION_BUTTON:
                m_bWaitOffsetClick = True
                break

    return 0

def SetPickInfo(self, pPickInfo) -> None:
    if not m_pCurBallonEffectData:
        return

    if not m_bWaitOffsetClick:
        return

    m_pGridItemPositionX.SetDouble(pPickInfo.vPickPos.x)
    m_pGridItemPositionY.SetDouble(pPickInfo.vPickPos.y)
    m_pGridItemPositionZ.SetDouble(pPickInfo.vPickPos.z)

    m_pCurBallonEffectData.SetPosition(pPickInfo.vPickPos)

    m_bWaitOffsetClick = False
