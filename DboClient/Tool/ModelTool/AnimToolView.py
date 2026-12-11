# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/AnimToolView.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/AnimToolView.cpp` (348 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimToolView.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from AnimToolView import *  # noqa: F403 (it is fine)
from AnimAttrView import *  # noqa: F403 (it is fine)
from RightToolView import *  # noqa: F403 (it is fine)

# CAnimToolView
CAnimToolView* CAnimToolView.m_pInstance = None

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CAnimToolView::IDD)
        def m_sAnimTime(_T) -> ",":
            m_bUpdate = False
            m_pCharacter = None
            m_pInstance = self
            m_pAnimData = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_EDIT1, m_sAnimTime)
    DDX_Control(pDX, IDC_SLIDER1, m_slideAnimTime)
    DDX_Control(pDX, IDC_BUTTON1, m_btAnimPlay)
    DDX_Control(pDX, IDC_BUTTON2, m_btAnimStop)
    DDX_Control(pDX, IDC_EDIT2, m_edAnimSpeed)
    DDX_Control(pDX, IDC_SPIN_ANIM_SPEED, m_spinAnimSpeed)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedButton2):
        def ON_BN_CLICKED(arg0, OnBnClickedButton1):
            def ON_NOTIFY(arg0, arg1, OnDeltaposSpinAnimSpeed):
                def ON_EN_CHANGE(arg0, OnEnChangeEdit2):
                    def END_MESSAGE_MAP():


                        # CAnimToolView diagnostics

                        # #ifdef _DEBUG  (preprocessor? i barely know her)
                        def AssertValid(self) -> None:
                            CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG

def GetInstance(self) -> "CAnimToolView":
    return m_pInstance

def SetInit(self, pCharacter, pAnimData) -> None:
    if pCharacter == None or pAnimData == None:
        m_pCharacter = None
        SetEnable(False)
    else:
        m_pCharacter = pCharacter
        m_pAnimData = pAnimData
        m_pCharacter.SetAnimUpdate(True)
        strAnimSpeed: "CString" = None
        strAnimSpeed.Format(L"%.1f", m_pCharacter.GetAnimSpeed())
        m_edAnimSpeed.SetWindowText(strAnimSpeed)

        InitMarker()

def SetEnable(self, bEnable) -> None:
    m_bUpdate = bEnable
    if bEnable:
        m_btAnimPlay.EnableWindow(False)
        m_btAnimStop.EnableWindow(True)
    else:
        m_btAnimPlay.EnableWindow(False)
        m_btAnimStop.EnableWindow(False)

    m_slideAnimTime.EnableWindow(bEnable)
    m_spinAnimSpeed.EnableWindow(bEnable)
    m_edAnimSpeed.EnableWindow(bEnable)


def SetAnimTime(self, fCurrentTime, fTotalTime) -> None:
    m_sAnimTime.Format(L"%.2f/%.2f", fCurrentTime, fTotalTime)

    nMax = (fTotalTime * 100.0)
    nValue = (fCurrentTime * 100.0)
    m_slideAnimTime.SetRangeMax(nMax)
    m_slideAnimTime.SetPos(nValue)

    UpdateData(False)

def InitMarker(self) -> None:
    if not m_pAnimData:
        return

    CAnimAttrView.GetInstance().SetInit(None, None)

    m_slideAnimTime.ClearMarker()
    m_pCharacter.Update(0.1)
    SetAnimTime(m_pCharacter.GetBaseCurrentAnimTime(), m_pCharacter.GetBaseDurationAnimTime())

    for i in range(0, m_pAnimData.vecAnimEvent.size()):
        pAnim = m_pAnimData.vecAnimEvent[i]
        if pAnim.fTime > 0.0 and pAnim.eEventID == EVENT_ANIM_HIT:
            nPos = TimeToPos(pAnim.fTime)
            m_slideAnimTime.AddMarker(nPos, pAnim)

def Update(self) -> None:
    if m_pCharacter and m_pCharacter.GetAnimUpdate():
        SetAnimTime(m_pCharacter.GetBaseCurrentAnimTime(), m_pCharacter.GetBaseDurationAnimTime())


def OnBnClickedButton2(self) -> None:
    if not m_pCharacter:
        return

    m_btAnimPlay.EnableWindow(True)
    m_btAnimStop.EnableWindow(False)

    m_pCharacter.SetAnimUpdate(False)

def OnBnClickedButton1(self) -> None:
    if not m_pCharacter:
        return

    m_btAnimPlay.EnableWindow(False)
    m_btAnimStop.EnableWindow(True)

    m_pCharacter.SetAnimUpdate(True)

def ChangeAnimPlay(self) -> None:
    if not m_pCharacter:
        return

    bUpdate = m_pCharacter.GetAnimUpdate()
    if bUpdate:
        OnBnClickedButton2()
    else:
        OnBnClickedButton1()


def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL":
    match message:
        case EXSM_POS_CHANGED:
            OnSlidePosChanged()
        break
        case EXSM_MARKER_ADD:
            break
        case EXSM_MARKER_SELECT:
            OnSlideMarkerSelect()
        break
        case EXSM_MARKER_REMOVE:
            OnSlideMarkerRemove(lParam)
        break
        case EXSM_MARKER_POS_CHANGED:
            OnSlideMarkerMove()
        break
        case EXSM_MARKER_POS_CHANGE_END:
            OnSlideMarkerChanged()
        break

    return CFormView.OnWndMsg(message, wParam, lParam, pResult)

def OnSlidePosChanged(self) -> None:
    # 슬라이더의 값이 변경되었을때.
    nPos = m_slideAnimTime.GetPos()
    fTime = nPos / 100.0
    m_pCharacter.SetBaseCurrentAnimTime(fTime)

    m_sAnimTime.Format(L"%.2f/%.2f", fTime, m_pCharacter.GetBaseDurationAnimTime())
    UpdateData(False)

def OnSlideMarkerSelect(self) -> None:
    # NOTE: AddMarker떄도 이 메소드가 호출된다.

    pSliderMarker = m_slideAnimTime.GetSelectMarker()
    if pSliderMarker and m_pCharacter and m_pAnimData:
        # 데이터가 없는 경우 생성하여 프로퍼티에 추가한다.
        if pSliderMarker.m_pAnimEvent == None:
            pEventHit = SEventAnimHit()
            pEventHit.fTime = PosToTime(pSliderMarker.m_nPoint)
            m_pAnimData.vecAnimEvent.push_back(pEventHit)
            pSliderMarker.m_pAnimEvent = pEventHit
            CRightToolView.GetInstance().SetAnimEventData(m_pAnimData)

        CAnimAttrView.GetInstance().SetInit(m_pCharacter, pSliderMarker.m_pAnimEvent)

def OnSlideMarkerMove(self) -> None:
    # 마커가 움직일때 오른쪽 AttrView의 정보도 갱신하여 준다.
    pSliderMarker = m_slideAnimTime.GetSelectMarker()
    if pSliderMarker and m_pCharacter and m_pAnimData:
        pSliderMarker.m_pAnimEvent.fTime = PosToTime(pSliderMarker.m_nPoint)
        #CRightToolView::GetInstance()->SetAnimEventData(m_pAnimData);
        CAnimAttrView.GetInstance().SetInit(m_pCharacter, pSliderMarker.m_pAnimEvent)

def OnSlideMarkerChanged(self) -> None:
    # 이동이 완료되었을때 호출한다.
    CRightToolView.GetInstance().SetAnimEventData(m_pAnimData)

def OnSlideMarkerRemove(self, pRemovedMarker) -> None:
    if pRemovedMarker and m_pAnimData:
        list.iterator it
        for it in range(m_pAnimData.vecAnimEvent.begin(), m_pAnimData.vecAnimEvent.end()):
            pEventAnim = *it
            if pEventAnim and (pEventAnim == pRemovedMarker.m_pAnimEvent):
                # vector에서 삭제한다.
                m_pAnimData.vecAnimEvent.erase(it)
                break

    CRightToolView.GetInstance().SetAnimEventData(m_pAnimData)
    CAnimAttrView.GetInstance().SetInit(None, None)

def SetMarkerPos(self, pEventAnim) -> None:
    if not pEventAnim:
        return

    m_slideAnimTime.SetSelectMarkerPos(TimeToPos(pEventAnim.fTime))

def PosToTime(self, nPos) -> "RwReal":
    if not m_pCharacter:
        return 0.0

    return (nPos / m_slideAnimTime.GetRangeMax()) * m_pCharacter.GetBaseDurationAnimTime()

def TimeToPos(self, fTime) -> "int":
    return ((fTime * 100.0) + 0.5)


def OnDeltaposSpinAnimSpeed(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)

    if not m_pCharacter:
        return

    strAnimSpeed: "CString" = None
    m_edAnimSpeed.GetWindowText(strAnimSpeed)
    fAnimSpeed = _wtof(strAnimSpeed)
    fOffset = 0.1

    if pNMUpDown.iDelta < 0:
        fAnimSpeed += fOffset
    else:
        fAnimSpeed -= fOffset

    m_pCharacter.SetAnimSpeed(fAnimSpeed)
    strAnimSpeed.Format(L"%.1f", fAnimSpeed)
    m_edAnimSpeed.SetWindowText(strAnimSpeed)

    *pResult = 0

def OnEnChangeEdit2(self) -> None:
    if not m_pCharacter:
        return

    strAnimSpeed: "CString" = None
    m_edAnimSpeed.GetWindowText(strAnimSpeed)
    fAnimSpeed = _wtof(strAnimSpeed)
    m_pCharacter.SetAnimSpeed(fAnimSpeed)
