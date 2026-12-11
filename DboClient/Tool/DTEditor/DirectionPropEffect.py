# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropEffect.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropEffect.cpp` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirectionPropEffect.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DirectionPropEffect import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLCENode import *  # noqa: F403 (it is fine)

# DTEdit
from DTEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from DirectionPane import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eGridItemID(IntEnum):
        GRID_ITEM_EFFECT_NAME = auto()

# CDirectionPropEffect

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pCurEffectData(NULL)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_REGISTERED_MESSAGE(arg0, arg1):
                def END_MESSAGE_MAP():



                    # CDirectionPropEffect 메시지 처리기입니다.



                    def OnCreate(self, lpCreateStruct) -> "int":
                        if CWnd.OnCreate(lpCreateStruct) == -1:
                            return -1

                        # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                        if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDS_STRING_EFFECT):
                            strTemp: "CString" = None


                            # Direction type
                            m_pCategoryItem = m_PropGrid.AddCategory("Direction Type")

                            strTemp.LoadString(IDS_STRING_EFFECT)
                            m_pDirectionTypeItemEnum = (m_pCategoryItem.AddChildItem(CPropertyGridItemEnum(_T("Type"), 1)))
                            m_pDirectionTypeItemEnum.GetConstraints().AddConstraint(strTemp, 1)
                            m_pDirectionTypeItemEnum.SetEnum(1)
                            m_pDirectionTypeItemEnum.SetReadOnly(True)

                            m_pCategoryItem.Expand()

                            # Effect name
                            m_pCategoryItem = m_PropGrid.AddCategory("Effect Name")

                            m_pEffectName = m_pCategoryItem.AddChildItem(CPropertyGridItem(_T("Effect name"), _T("")))
                            m_pEffectName.SetID(GRID_ITEM_EFFECT_NAME)
                            m_pEffectName.SetComboList(True)

                            setTemp: "set" = None
                            pEffectNameConstraints = m_pEffectName.GetConstraints()
                            mapEffectProperty = CNtlPLPropertyContainer.GetInstance().Gets(PLENTITY_EFFECT)
                            it = mapEffectProperty.begin()
                            while True:  # was: for(; it != mapEffectProperty.end(); ++it)  TODO(snake): figure out what this loop does
                                strEffectName = it.first
                                sEffectName = (strEffectName.c_str())

                                sEffectName.MakeLower()

                                if sEffectName.Find("obj") != -1:
                                    setTemp.insert(strEffectName.c_str())

                            it_set = setTemp.begin()
                            while True:  # was: for(; it_set != setTemp.end() ; ++it_set)  TODO(snake): figure out what this loop does
                                pEffectNameConstraints.AddConstraint( ((*it_set).c_str()) )

                            m_pCategoryItem.Expand()

                        return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    CSize sz(0)

    if m_PropGrid.GetSafeHwnd():
        m_PropGrid.MoveWindow(0, sz.cy, cx, cy - sz.cy)

def SetProperty(self, pNode) -> None:
    m_pCurEffectData = pNode

    m_pEffectName.SetValue( ( m_pCurEffectData.GetEffectName().c_str() ) )

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if lParam != 0:
        pItem = lParam

        match pItem.GetID():
            case GRID_ITEM_EFFECT_NAME:
                strName = m_pEffectName.GetValue()

                if m_pCurEffectData:
                    m_pCurEffectData.SetEffectName( strName )

                break

    return 0
