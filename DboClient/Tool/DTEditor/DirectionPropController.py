# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropController.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropController.cpp` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirectionPropController.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DirectionPropController import *  # noqa: F403 (it is fine)

# simulation
from NtlSLTBCrowdController import *  # noqa: F403 (it is fine)
from NtlSLTBCrowdManager import *  # noqa: F403 (it is fine)

# DTEdit
from DTEditor import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eGridItemID(IntEnum):
        GRID_ITEM_LIFE_TIME = auto()
        GRID_ITEM_LOOP = auto()

        GRID_ITEM_POSITION_X = auto()
        GRID_ITEM_POSITION_Y = auto()
        GRID_ITEM_POSITION_Z = auto()


def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pCurController(NULL)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_REGISTERED_MESSAGE(arg0, arg1):
                def END_MESSAGE_MAP():



                    # CDirectionPropController 메시지 처리기입니다.



                    def OnCreate(self, lpCreateStruct) -> "int":
                        if CWnd.OnCreate(lpCreateStruct) == -1:
                            return -1

                        # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                        if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDS_STRING_SOUND):
                            strTemp: "CString" = None


                            # ControllerType
                            m_pCategoryItem = m_PropGrid.AddCategory("Controller Type")

                            m_pLifeTime = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Life Time"), 0, _T("%.6f"))))
                            m_pLifeTime.SetID(GRID_ITEM_LIFE_TIME)

                            m_pLoop = (m_pCategoryItem.AddChildItem(CPropertyGridItemBool(_T("Loop"), False)))
                            m_pLoop.SetID(GRID_ITEM_LOOP)

                            m_pCategoryItem.Expand()

                            # Entry position
                            m_pCategoryItem = m_PropGrid.AddCategory("Entry Position")

                            m_pEntryPositionX = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("X"), 0, _T("%.6f"))))
                            m_pEntryPositionX.SetID(GRID_ITEM_POSITION_X)

                            m_pEntryPositionY = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Y"), 0, _T("%.6f"))))
                            m_pEntryPositionY.SetID(GRID_ITEM_POSITION_Y)

                            m_pEntryPositionZ = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Z"), 0, _T("%.6f"))))
                            m_pEntryPositionZ.SetID(GRID_ITEM_POSITION_Z)

                            m_pCategoryItem.Expand()

                        return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    CSize sz(0)

    if m_PropGrid.GetSafeHwnd():
        m_PropGrid.MoveWindow(0, sz.cy, cx, cy - sz.cy)

def SetProperty(self, pController) -> None:
    v3Pos = pController.GetPosition()

    m_pLifeTime.SetDouble( pController.GetLifeTime() )
    m_pLoop.SetBool( pController.IsLoop() )

    m_pEntryPositionX.SetDouble(v3Pos.x)
    m_pEntryPositionY.SetDouble(v3Pos.y)
    m_pEntryPositionZ.SetDouble(v3Pos.z)

    m_pCurController = pController

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if lParam != 0:
        pItem = lParam

        match pItem.GetID():
            case GRID_ITEM_LIFE_TIME:
                m_pCurController.SetLifeTime( m_pLifeTime.GetDouble() )
                break
            case GRID_ITEM_LOOP:
                m_pCurController.SetLoop( m_pLoop.GetBool() )
                break
            case GRID_ITEM_POSITION_X:
                case GRID_ITEM_POSITION_Y:
                    case GRID_ITEM_POSITION_Z:
                        if m_pCurController:
                            vEntryPos: "RwV3d" = None

                            vEntryPos.x = m_pEntryPositionX.GetDouble()
                            vEntryPos.y = m_pEntryPositionY.GetDouble()
                            vEntryPos.z = m_pEntryPositionZ.GetDouble()

                            m_pCurController.SetPosition(vEntryPos)

                        break

    return 0
