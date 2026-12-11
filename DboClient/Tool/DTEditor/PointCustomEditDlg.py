# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointCustomEditDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/PointCustomEditDlg.cpp` (300 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PointCustomEditDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from PointCustomEditDlg import *  # noqa: F403 (it is fine)
from CustomItems import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)



IDC_PROPERTY_CUSTOM = 201


CUSTOM_ITEM_SOUND_LOOP = 1000
FILEBOX_FILTER_SOUND = "Sound File(*.wav;*.ogg;*.mp3)|*.wav;*.ogg;*.mp3||"

CUSTOM_CURVE_RECT_SIZE = 20
CUSTOM_CURVE_RECT_INTERVAL = 20
CUSTOM_CURVE_SEL_RECT_SIZE = 24


# CPointCustomEditDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPointCustomEditDlg::IDD, pParent)
        m_nCurveNum = 3
        m_nSelIdx = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CUSVE_SOUND_LOOP, m_btnLoop)
    DDX_Control(pDX, IDC_CUSVE_SOUND_FILENAME, m_editFileName)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_REGISTERED_MESSAGE(arg0, arg1):
            def ON_WM_PAINT():
                def ON_WM_DESTROY():
                    def ON_WM_LBUTTONDOWN():
                        def ON_BN_CLICKED(arg0, OnBnClickedCusveSoundLoop):
                            def ON_EN_CHANGE(arg0, OnEnChangeCusveSoundFilename):
                                def ON_BN_CLICKED(arg0, OnBnClickedCusveSoundClear):
                                    def END_MESSAGE_MAP():

                                        def OnPropUpdate(self) -> None:
                                            m_nCurveNum = 0
                                            m_nSelIdx = 0

                                            m_btnLoop.SetCheck(False)
                                            SetDlgItemText(IDC_CUSVE_SOUND_FILENAME, "")

                                            Invalidate(True)

def OnPropSelectUpdate(self, nSx, nEx) -> None:
    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    pSplineProp = pDTSplineProp.GetSplineProp()
    pCustomData = pDTSplineProp.GetSplineCustomData(nSx*pSplineProp.iCurveSubDivision)

    m_nCurveNum = pSplineProp.iCurveSubDivision
    m_nSelIdx = 0

    m_btnLoop.SetCheck(False)
    SetDlgItemText(IDC_CUSVE_SOUND_FILENAME, "")

    if pCustomData:
        if pCustomData.bSoundLoop:
            m_btnLoop.SetCheck(True)

        if strlen(pCustomData.chSoundFile) > 0:
            SetDlgItemText(IDC_CUSVE_SOUND_FILENAME, pCustomData.chSoundFile)

    Invalidate(True)

def InData(self) -> None:
    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    int nSelSx, nSelEx
    GetActiveSelectControlPoint(nSelSx, nSelEx)

    pSplineProp = pDTSplineProp.GetSplineProp()
    pCustomData = pDTSplineProp.GetSplineCustomData(nSelSx*pSplineProp.iCurveSubDivision + m_nSelIdx)

    m_btnLoop.SetCheck(False)
    SetDlgItemText(IDC_CUSVE_SOUND_FILENAME, "")

    if pCustomData:
        if pCustomData.bSoundLoop:
            m_btnLoop.SetCheck(True)

        if strlen(pCustomData.chSoundFile) > 0:
            SetDlgItemText(IDC_CUSVE_SOUND_FILENAME, pCustomData.chSoundFile)

def OutData(self) -> None:
    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    int nSelSx, nSelEx
    GetActiveSelectControlPoint(nSelSx, nSelEx)

    bLoop: "RwBool" = None
    if m_btnLoop.GetCheck():
        bLoop = True
    else:
        bLoop = False

    str: "CString" = None
    GetDlgItemText(IDC_CUSVE_SOUND_FILENAME, str)

    if str.GetLength() > 0 and str.GetLength() < SPLINE_CUSTOM_SOUND_FILNE_LEN:
        pSplineProp = pDTSplineProp.GetSplineProp()
        pDTSplineProp.SetSplineCustomSoundData(nSelSx*pSplineProp.iCurveSubDivision + m_nSelIdx, str, bLoop)

def GetCurveRect(self, nIdx) -> "CRect":
    rt: "CRect" = None
    rt.SetRect(m_rtCurveArea.left + (CUSTOM_CURVE_RECT_SIZE + CUSTOM_CURVE_RECT_INTERVAL)*nIdx, m_rtCurveArea.top, m_rtCurveArea.left + (CUSTOM_CURVE_RECT_SIZE + CUSTOM_CURVE_RECT_INTERVAL)*nIdx+CUSTOM_CURVE_RECT_SIZE, m_rtCurveArea.top + CUSTOM_CURVE_RECT_SIZE)

    return rt

# CPointCustomEditDlg 메시지 처리기입니다.

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    CRect rtCustom, rtDlg, rtCurve

    GetClientRect(rtDlg)
    ClientToScreen(rtDlg)

    pCurveWnd = GetDlgItem(IDC_CUSTOM_CURVE_POINT)
    pCurveWnd.GetClientRect(rtCurve)
    pCurveWnd.ClientToScreen(rtCurve)

    m_rtCurveArea.SetRect(rtCurve.left - rtDlg.left, rtCurve.top - rtDlg.top, rtCurve.left - rtDlg.left + rtCurve.Width(), rtCurve.top - rtDlg.top + rtCurve.Height())

    m_rtCurveArea.left += 10
    m_rtCurveArea.top = m_rtCurveArea.top + (m_rtCurveArea.Height() - CUSTOM_CURVE_RECT_SIZE)/2
    m_rtCurveArea.bottom = m_rtCurveArea.top + CUSTOM_CURVE_RECT_SIZE

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def OnAttributeNotify(self, wParam, lParam) -> "LRESULT":
    if lParam != 0:
        pass  # TODO(snake): port the rest of this
        #		OnItemValueChangedGridNotify(wParam, lParam);

    return 0

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CDialog::OnPaint()을(를) 호출하지 마십시오.

    rt: "CRect" = None

    if m_nCurveNum > 0:
        for i in range(0, m_nCurveNum):
            rt = GetCurveRect(i)

            if i == m_nSelIdx:
                dc.FillSolidRect(rt, RGB(170, 13, 60))
                dc.Draw3dRect(rt, RGB(232, 17, 82), RGB(87, 6, 31))
            else:
                dc.FillSolidRect(rt, RGB(170, 170, 60))
                dc.Draw3dRect(rt, RGB(232, 232, 82), RGB(87, 87, 31))

def OnDestroy(self) -> None:
    CDialog.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def OnLButtonDown(self, nFlags, point) -> None:
    if m_nCurveNum > 0:
        for i in range(0, m_nCurveNum):
            rt = GetCurveRect(i)
            if rt.PtInRect(point):
                m_nSelIdx = i
                InData()
                Invalidate(True)
                break

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonDown(nFlags, point)

def OnBnClickedCusveSoundLoop(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    OutData()

def OnEnChangeCusveSoundFilename(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우, 이 컨트롤은
    # CDialog::OnInitDialog() 함수를 재지정하고  마스크에 OR 연산하여 설정된
    # ENM_CHANGE 플래그를 지정하여 CRichEditCtrl().SetEventMask()를 호출해야만
    # 해당 알림 메시지를 보냅니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.

    OutData()

def OnBnClickedCusveSoundClear(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    m_btnLoop.SetCheck(False)
    SetDlgItemText(IDC_CUSVE_SOUND_FILENAME, "")

    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    int nSelSx, nSelEx
    GetActiveSelectControlPoint(nSelSx, nSelEx)
    pSplineProp = pDTSplineProp.GetSplineProp()
    pDTSplineProp.ClearSplineCustomData(nSelSx*pSplineProp.iCurveSubDivision + m_nSelIdx)
