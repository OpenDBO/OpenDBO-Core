# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropBallon.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropBallon.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirectionPropBallon.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DirectionPropBallon import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLCENode import *  # noqa: F403 (it is fine)

# DTEdit
from DTEditor import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eGridItemID(IntEnum):
        GRID_ITEM_BALLON_TABLE_ID = auto()

        GRID_ITEM_BALLON_INSTANCE_TIME = auto()
        GRID_ITEM_BALLON_LIFE_TIME = auto()

        GRID_ITEM_BALLON_START_BUTTON = auto()
        GRID_ITEM_BALLON_END_BUTTON = auto()

# CDirectionPropBallon

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pCurBallonData(NULL)
        ,m_ePositionModifyMode(PM_INVALID)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_SHOWWINDOW():
                def ON_REGISTERED_MESSAGE(arg0, arg1):
                    def END_MESSAGE_MAP():



                        # CDirectionPropBallon 메시지 처리기입니다.



                        def OnCreate(self, lpCreateStruct) -> "int":
                            if CWnd.OnCreate(lpCreateStruct) == -1:
                                return -1

                            # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                            if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDS_STRING_BALLON):
                                strTemp: "CString" = None


                                # Direction type
                                m_pCategoryItem = m_PropGrid.AddCategory("Direction Type")

                                strTemp.LoadString(IDS_STRING_BALLON)
                                m_pDirectionTypeItemEnum = (m_pCategoryItem.AddChildItem(CPropertyGridItemEnum(_T("Type"), 1)))
                                m_pDirectionTypeItemEnum.GetConstraints().AddConstraint(strTemp, 1)
                                m_pDirectionTypeItemEnum.SetEnum(1)
                                m_pDirectionTypeItemEnum.SetReadOnly(True)

                                # Ballon text table
                                m_pCategoryItem.Expand()
                                m_pCategoryItem = m_PropGrid.AddCategory("Ballon Text Table")

                                m_pGridItemTableIndex = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("Text Table ID"), 0)))
                                m_pGridItemTableIndex.SetID(GRID_ITEM_BALLON_TABLE_ID)

                                # Time
                                m_pCategoryItem.Expand()
                                m_pCategoryItem = m_PropGrid.AddCategory("Time")

                                m_pGridItemInstanceTime = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("Instance Time"), 0)))
                                m_pGridItemInstanceTime.SetID(GRID_ITEM_BALLON_INSTANCE_TIME)

                                m_pGridItemLifeTime = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("Life Time"), 0)))
                                m_pGridItemLifeTime.SetID(GRID_ITEM_BALLON_LIFE_TIME)

                                # Absoluteness Position
                                m_pCategoryItem.Expand()
                                m_pCategoryItem = m_PropGrid.AddCategory("Absoluteness Position")

                                m_pGridItemStartButton = m_pCategoryItem.AddChildItem(CCustomItemButton(_T("Start Positoin Click"), False, True))
                                m_pGridItemStartButton.SetID(GRID_ITEM_BALLON_START_BUTTON)

                                m_pGridItemPositionStartX = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("Start X"), 0)))
                                m_pGridItemPositionStartX.SetReadOnly(True)

                                m_pGridItemPositionStartY = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("Start Y"), 0)))
                                m_pGridItemPositionStartY.SetReadOnly(True)

                                m_pGridItemPositionStartZ = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("Start Z"), 0)))
                                m_pGridItemPositionStartZ.SetReadOnly(True)

                                m_pGridItemEndButton = m_pCategoryItem.AddChildItem(CCustomItemButton(_T("End Positoin Click"), True, True))
                                m_pGridItemEndButton.SetID(GRID_ITEM_BALLON_END_BUTTON)

                                m_pGridItemPositionEndX = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("End X"), 0)))
                                m_pGridItemPositionEndX.SetReadOnly(True)

                                m_pGridItemPositionEndY = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("End Y"), 0)))
                                m_pGridItemPositionEndY.SetReadOnly(True)

                                m_pGridItemPositionEndZ = (m_pCategoryItem.AddChildItem(CPropertyGridItemNumber(_T("End Z"), 0)))
                                m_pGridItemPositionEndZ.SetReadOnly(True)

                            return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    CSize sz(0)

    if m_PropGrid.GetSafeHwnd():
        m_PropGrid.MoveWindow(0, sz.cy, cx, cy - sz.cy)

def OnShowWindow(self, bShow, nStatus) -> None:
    CWnd.OnShowWindow(bShow, nStatus)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if not bShow:
        m_ePositionModifyMode = PM_INVALID

def SetProperty(self, pNode) -> None:
    m_pCurBallonData = pNode

    m_pGridItemTableIndex.SetNumber( m_pCurBallonData.GetTblIdx() )

    m_pGridItemInstanceTime.SetNumber( m_pCurBallonData.GetInstanceTime() )
    m_pGridItemLifeTime.SetNumber( m_pCurBallonData.GetLifeTime() )

    v3Start = m_pCurBallonData.GetBallonRectStart()
    v3End = m_pCurBallonData.GetBallonRectEnd()

    m_pGridItemPositionStartX.SetNumber( v3Start.x )
    m_pGridItemPositionStartY.SetNumber( v3Start.y )
    m_pGridItemPositionStartZ.SetNumber( v3Start.z )
    m_pGridItemPositionEndX.SetNumber( v3End.x )
    m_pGridItemPositionEndY.SetNumber( v3End.y )
    m_pGridItemPositionEndZ.SetNumber( v3End.z )

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if not m_pCurBallonData:
        return 0

    if lParam != 0:
        pItem = lParam

        match pItem.GetID():
            case GRID_ITEM_BALLON_TABLE_ID:
                m_pCurBallonData.SetTblIdx( m_pGridItemTableIndex.GetNumber() )
                break
            case GRID_ITEM_BALLON_INSTANCE_TIME:
                m_pCurBallonData.SetInstanceTime( m_pGridItemInstanceTime.GetNumber() )
                break
            case GRID_ITEM_BALLON_LIFE_TIME:
                m_pCurBallonData.SetLifeTime( m_pGridItemLifeTime.GetNumber() )
                break
            case GRID_ITEM_BALLON_START_BUTTON:
                m_ePositionModifyMode = PM_START
                break
            case GRID_ITEM_BALLON_END_BUTTON:
                m_ePositionModifyMode = PM_END
                break

    return 0

def SetPickInfo(self, pPickInfo) -> None:
    if not m_pCurBallonData:
        return

    if m_ePositionModifyMode == PM_START:
        v3Pos = m_pCurBallonData.GetBallonRectEnd()
        m_pCurBallonData.SetBallonRect(pPickInfo.vPickPos, v3Pos)

        m_pGridItemPositionStartX.SetNumber( pPickInfo.vPickPos.x )
        m_pGridItemPositionStartY.SetNumber( pPickInfo.vPickPos.y )
        m_pGridItemPositionStartZ.SetNumber( pPickInfo.vPickPos.z )

        m_ePositionModifyMode = PM_INVALID
    elif m_ePositionModifyMode == PM_END:
        v3Pos = m_pCurBallonData.GetBallonRectStart()
        m_pCurBallonData.SetBallonRect(v3Pos, pPickInfo.vPickPos)

        m_pGridItemPositionEndX.SetNumber( pPickInfo.vPickPos.x )
        m_pGridItemPositionEndY.SetNumber( pPickInfo.vPickPos.y )
        m_pGridItemPositionEndZ.SetNumber( pPickInfo.vPickPos.z )

        m_ePositionModifyMode = PM_INVALID
