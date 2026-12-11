# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PropertyPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/PropertyPane.cpp` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropertyPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)


# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)

# CPropertyPane

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        m_pDTProp = None
        m_pSplineProp = SSplineProp


def __del__(self):
    del m_pSplineProp

def SetPropToGdi(self) -> None:
    m_pSplineControlItem.SetHidden(False)
    m_pSplineCurveItem.SetHidden(False)
    m_pSplineUtilItem.SetHidden(False)

    m_pSplineShape.SetEnum((m_pSplineProp.eShape+1))
    m_pSplineTime.SetDouble(m_pSplineProp.fTime)
    m_pSplineCtrlCnt.SetNumber(m_pSplineProp.iCtrlNum)
    m_pSplineCurveDiv.SetNumber(m_pSplineProp.iCurveSubDivision)
    m_pSplineCurveCircleRadius.SetDouble(m_pSplineProp.fRadius)
    m_pSplineCurveCircleCnt.SetNumber(m_pSplineProp.iRotNum)
    m_pSplineCurveCircleHeight.SetDouble(m_pSplineProp.fDist)

    pDTSpline = m_pDTProp

    bUseWorldPos = pDTSpline.IsUseWorldPosition()

    m_pSplineUtilUseWorldPos.SetBool(bUseWorldPos)

    bUseUniformLerp = pDTSpline.IsUniformLerp()
    fUniformSpeed = pDTSpline.GetUniformSpeed()

    m_pSplineUtilUseUniformLerp.SetBool(bUseUniformLerp)
    m_pSplineUtilUniformSpeed.SetDouble(fUniformSpeed)

def SetGdiToProp(self) -> None:
    m_pSplineProp.eShape = (m_pSplineShape.GetEnum()-1)
    m_pSplineProp.fTime = m_pSplineTime.GetDouble()
    m_pSplineProp.iCtrlNum = m_pSplineCtrlCnt.GetNumber()
    m_pSplineProp.iCurveSubDivision = m_pSplineCurveDiv.GetNumber()
    m_pSplineProp.fRadius = m_pSplineCurveCircleRadius.GetDouble()
    m_pSplineProp.iRotNum = m_pSplineCurveCircleCnt.GetNumber()
    m_pSplineProp.fDist = m_pSplineCurveCircleHeight.GetDouble()

    pDTSpline = m_pDTProp

    bUseWorldPos = m_pSplineUtilUseWorldPos.GetBool()
    pDTSpline.SetEnableWorldPosition(bUseWorldPos)

    bUniformLerp = m_pSplineUtilUseUniformLerp.GetBool()
    fUniformSpeed = m_pSplineUtilUniformSpeed.GetDouble()
    pDTSpline.SetEnableUniformLerp(bUniformLerp)
    pDTSpline.SetUniformSpeed(fUniformSpeed)

def ActiveSplineProp(self, pDTProp, pPropData) -> None:
    m_pDTProp = pDTProp
    memcpy(m_pSplineProp, pPropData, len(SSplineProp))
    SetPropToGdi()

def DeActiveSplineProp(self) -> None:
    m_pDTProp = None

    m_pSplineControlItem.SetHidden(True)
    m_pSplineCurveItem.SetHidden(True)

def DeleteSplineProp(self, pDTProp) -> None:
    if m_pDTProp == pDTProp:
        m_pDTProp = None

        m_pSplineControlItem.SetHidden(True)
        m_pSplineCurveItem.SetHidden(True)

def RefreshSplineProp(self) -> None:
    if m_pDTProp == None:
        return

    memcpy(m_pSplineProp, m_pDTProp.GetData(), len(SSplineProp))
    SetPropToGdi()

def RebuildProp(self) -> None:
    UpdateData(True)

    SetGdiToProp()

def GetActivePropData(self) -> None:
    return m_pSplineProp

def SetStandardPosition(self, vPos) -> None:
    if m_pDTProp == None:
        return

    pDTSpline = m_pDTProp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_REGISTERED_MESSAGE(arg0, arg1):
                def END_MESSAGE_MAP():


                    # CPropertyPane 메시지 처리기입니다.

                    IDC_PROPERTY_GRID = 101

                    def OnCreate(self, lpCreateStruct) -> "int":
                        if CWnd.OnCreate(lpCreateStruct) == -1:
                            return -1

                        # TODO:  여기에 특수화된 작성 코드를 추가합니다.

                        if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDC_PROPERTY_GRID):

                            # spline
                            m_pSplineControlItem = m_PropGrid.AddCategory("Spline control point")

                            m_pSplineShape = (m_pSplineControlItem.AddChildItem(CPropertyGridItemEnum(_T("Shape"), 1)))
                            m_pSplineShape.GetConstraints().AddConstraint(_T("Line"), 1)
                            m_pSplineShape.GetConstraints().AddConstraint(_T("Circle"), 2)
                            m_pSplineShape.GetConstraints().AddConstraint(_T("Hurricane"), 3)
                            m_pSplineShape.SetEnum(1)

                            m_pSplineTime = m_pSplineControlItem.AddChildItem(CPropertyGridItemDouble(_T("Time"), 1.0))
                            m_pSplineCtrlCnt = m_pSplineControlItem.AddChildItem(CPropertyGridItemNumber(_T("Control Count"), 10))

                            m_pSplineControlItem.SetHidden(True)
                            m_pSplineControlItem.Expand()

                            m_pSplineCurveItem = m_PropGrid.AddCategory("Spline curve point")
                            m_pSplineCurveDiv = m_pSplineCurveItem.AddChildItem(CPropertyGridItemNumber(_T("Curve Division"), 4))
                            m_pSplineCurveCircleRadius = m_pSplineCurveItem.AddChildItem(CPropertyGridItemDouble(_T("Circle Radius"), 1.0))
                            m_pSplineCurveCircleCnt = m_pSplineCurveItem.AddChildItem(CPropertyGridItemNumber(_T("Circle Count"), 3))
                            m_pSplineCurveCircleHeight = m_pSplineCurveItem.AddChildItem(CPropertyGridItemDouble(_T("Circle Total Height"), 3.0))
                            m_pSplineCurveItem.SetHidden(True)
                            m_pSplineCurveItem.Expand()

                            m_pSplineUtilItem = m_PropGrid.AddCategory("Spline util data")
                            m_pSplineUtilUseWorldPos = m_pSplineUtilItem.AddChildItem(CPropertyGridItemBool(_T("Use World Pos"), False))
                            m_pSplineUtilUseWorldPos.SetID(100)
                            m_pSplineUtilUseUniformLerp = m_pSplineUtilItem.AddChildItem(CPropertyGridItemBool(_T("Use Uniform lerp"), False))
                            m_pSplineUtilUseUniformLerp.SetID(200)
                            m_pSplineUtilUniformSpeed = m_pSplineUtilItem.AddChildItem(CPropertyGridItemDouble(_T("Uniform speed"), 10.0))
                            m_pSplineUtilUniformSpeed.SetID(300)

                            m_pSplineUtilItem.SetHidden(True)
                            m_pSplineUtilItem.Expand()

                        return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    CSize sz(0)

    if m_PropGrid.GetSafeHwnd():
        m_PropGrid.MoveWindow(0, sz.cy, cx, cy - sz.cy)


def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if lParam != 0:
        OnItemValueChangedGridNotify(wParam, lParam)

    return 0


def OnItemValueChangedGridNotify(self, wParam, lParam) -> None:
    pItem = lParam
    match pItem.GetID():
        case 100:
            if m_pDTProp:
                pDTSpline = m_pDTProp
                bUseWorldPos = m_pSplineUtilUseWorldPos.GetBool()
                pDTSpline.SetEnableWorldPosition(bUseWorldPos)
        break
        case 200:
            if m_pDTProp:
                pDTSpline = m_pDTProp
                bUseUniformLerp = m_pSplineUtilUseUniformLerp.GetBool()
                pDTSpline.SetEnableUniformLerp(bUseUniformLerp)
        break
        case 300:
            if m_pDTProp:
                pDTSpline = m_pDTProp
                fUniformSpeed = m_pSplineUtilUniformSpeed.GetDouble()
                pDTSpline.SetUniformSpeed(fUniformSpeed)


def OnEditChangedGridNotify(self, wParam, lParam) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # CPropertyGridItem* pItem = (CPropertyGridItem*)lParam;
    # switch(pItem->GetID())
    # {
    # case 300:
    # {
    # if(m_pDTProp)
    # {
    # CNtlDTSpline *pDTSpline = (CNtlDTSpline*)m_pDTProp;
    # RwReal fUniformSpeed	= (RwReal)m_pSplineUtilUniformSpeed->GetDouble();
    # pDTSpline->SetUniformSpeed(fUniformSpeed);
    # }
    # }
    # break;
    # };
