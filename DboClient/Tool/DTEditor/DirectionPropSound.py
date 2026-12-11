# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropSound.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropSound.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirectionPropSound.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DirectionPropSound import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLCENode import *  # noqa: F403 (it is fine)

# DTEdit
from DTEditor import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eGridItemID(IntEnum):
        GRID_ITEM_CHANNE_GROUP = auto()
        GRID_ITEM_SOUND_NAME = auto()
        GRID_ITEM_LOOP = auto()

        GRID_ITEM_OFFSET_BUTTON = auto()

        GRID_ITEM_OFFSET_X = auto()
        GRID_ITEM_OFFSET_Y = auto()
        GRID_ITEM_OFFSET_Z = auto()

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pCurSoundData(NULL)
        ,m_bWaitOffsetClick(False)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_SHOWWINDOW():
                def ON_REGISTERED_MESSAGE(arg0, arg1):
                    def END_MESSAGE_MAP():



                        # CDirectionPropSound 메시지 처리기입니다.



                        def OnCreate(self, lpCreateStruct) -> "int":
                            if CWnd.OnCreate(lpCreateStruct) == -1:
                                return -1

                            # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                            if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDS_STRING_SOUND):
                                strTemp: "CString" = None


                                # Direction type
                                m_pCategoryItem = m_PropGrid.AddCategory("Dirtaection Type")

                                strTemp.LoadString(IDS_STRING_SOUND)
                                m_pDirectionTypeItemEnum = (m_pCategoryItem.AddChildItem(CPropertyGridItemEnum(_T("Type"), 1)))
                                m_pDirectionTypeItemEnum.GetConstraints().AddConstraint(strTemp, 1)
                                m_pDirectionTypeItemEnum.SetEnum(1)
                                m_pDirectionTypeItemEnum.SetReadOnly(True)

                                m_pCategoryItem.Expand()

                                # Sound play
                                m_pCategoryItem = m_PropGrid.AddCategory("Sound Play")

                                m_pChannelGroup = (m_pCategoryItem.AddChildItem(CPropertyGridItemEnum(_T("ChannelGroup"), 1)))
                                m_pChannelGroup.GetConstraints().AddConstraint("UI", 1)
                                m_pChannelGroup.GetConstraints().AddConstraint("Event", 2)
                                m_pChannelGroup.GetConstraints().AddConstraint("Flash Music", 3)
                                m_pChannelGroup.GetConstraints().AddConstraint("Background Music", 4)
                                m_pChannelGroup.GetConstraints().AddConstraint("Avatar Voice", 5)
                                m_pChannelGroup.GetConstraints().AddConstraint("Avatar Effect", 6)
                                m_pChannelGroup.GetConstraints().AddConstraint("Voice", 7)
                                m_pChannelGroup.GetConstraints().AddConstraint("Effect", 8)
                                m_pChannelGroup.GetConstraints().AddConstraint("Environment", 9)
                                m_pChannelGroup.GetConstraints().AddConstraint("Region Noise", 10)
                                m_pChannelGroup.GetConstraints().AddConstraint("Weather Effect", 11)
                                m_pChannelGroup.GetConstraints().AddConstraint("Weather Music", 12)
                                m_pChannelGroup.SetEnum(1)
                                m_pChannelGroup.SetID(GRID_ITEM_CHANNE_GROUP)

                                m_pSoundName = m_pCategoryItem.AddChildItem(CPropertyGridItem(_T("File name"), _T("")))
                                m_pSoundName.SetID(GRID_ITEM_SOUND_NAME)

                                m_pGridItemLoop = (m_pCategoryItem.AddChildItem(CPropertyGridItemBool(_T("Loop"), False)))
                                m_pGridItemLoop.SetID(GRID_ITEM_LOOP)

                                m_pCategoryItem.Expand()

                                # Offset
                                m_pCategoryItem = m_PropGrid.AddCategory("Offset")

                                m_pGridItemOffsetButton = m_pCategoryItem.AddChildItem(CCustomItemButton(_T("Offset"), True, True))
                                m_pGridItemOffsetButton.SetID(GRID_ITEM_OFFSET_BUTTON)

                                m_pGridItemOffsetX = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("X"), 0, _T("%.6f"))))
                                m_pGridItemOffsetY = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Y"), 0, _T("%.6f"))))
                                m_pGridItemOffsetZ = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Z"), 0, _T("%.6f"))))

                                m_pGridItemOffsetX.SetID(GRID_ITEM_OFFSET_X)
                                m_pGridItemOffsetY.SetID(GRID_ITEM_OFFSET_Y)
                                m_pGridItemOffsetZ.SetID(GRID_ITEM_OFFSET_Z)

                                m_pCategoryItem.Expand()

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
        m_bWaitOffsetClick = False

def SetProperty(self, pNode) -> None:
    m_pCurSoundData = pNode

    m_pChannelGroup.SetEnum( m_pCurSoundData.GetChannelGroup() )
    m_pSoundName.SetValue( ( m_pCurSoundData.GetSoundName().c_str() ) )
    m_pGridItemLoop.SetBool( m_pCurSoundData.GetSoundLoop() )

    v3Pos = m_pCurSoundData.GetOffsetPos()

    m_pGridItemOffsetX.SetDouble(v3Pos.x)
    m_pGridItemOffsetY.SetDouble(v3Pos.y)
    m_pGridItemOffsetZ.SetDouble(v3Pos.z)

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if lParam != 0:
        pItem = lParam

        match pItem.GetID():
            case GRID_ITEM_CHANNE_GROUP:
                if m_pCurSoundData:
                    m_pCurSoundData.SetChannelGroup( m_pChannelGroup.GetEnum() )

                break
            case GRID_ITEM_SOUND_NAME:
                strName = m_pSoundName.GetValue()

                if m_pCurSoundData:
                    m_pCurSoundData.SetSoundName( strName )

                break
            case GRID_ITEM_LOOP:
                if m_pCurSoundData:
                    m_pCurSoundData.SetSoundLoop( m_pGridItemLoop.GetBool() )

                break
            case GRID_ITEM_OFFSET_BUTTON:
                m_bWaitOffsetClick = True
                break
            case GRID_ITEM_OFFSET_X:
                v3Pos = m_pCurSoundData.GetOffsetPos()
                v3Pos.x = m_pGridItemOffsetX.GetDouble()
                m_pCurSoundData.SetOffsetPos(v3Pos)
                break
            case GRID_ITEM_OFFSET_Y:
                v3Pos = m_pCurSoundData.GetOffsetPos()
                v3Pos.y = m_pGridItemOffsetY.GetDouble()
                m_pCurSoundData.SetOffsetPos(v3Pos)
                break
            case GRID_ITEM_OFFSET_Z:
                v3Pos = m_pCurSoundData.GetOffsetPos()
                v3Pos.z = m_pGridItemOffsetZ.GetDouble()
                m_pCurSoundData.SetOffsetPos(v3Pos)
                break

    return 0

def SetPickInfo(self, pPickInfo) -> None:
    if not m_bWaitOffsetClick:
        return

    m_pGridItemOffsetX.SetDouble(pPickInfo.vPickPos.x)
    m_pGridItemOffsetY.SetDouble(pPickInfo.vPickPos.y)
    m_pGridItemOffsetZ.SetDouble(pPickInfo.vPickPos.z)

    m_pCurSoundData.SetOffsetPos(pPickInfo.vPickPos)

    m_bWaitOffsetClick = False
