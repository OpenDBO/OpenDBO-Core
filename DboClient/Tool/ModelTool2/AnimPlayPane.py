# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/AnimPlayPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/AnimPlayPane.cpp` (727 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimPlayPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from AttackTypePane import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from AnimPlayPane import *  # noqa: F403 (it is fine)

CAnimPlayPane* CAnimPlayPane.m_pIntance = None

# CAnimPlayPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CAnimPlayPane::IDD)
        m_pIntance = self

        m_pCharacter = None
        m_pAnimData = None
        m_pEventHit = None
        m_pEventSound = None
        m_pEventClipBoard = None
        m_pObject = None
        m_eAnimPlayPaneState = ANIMPLAYPANE_CHARACTER

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SLIDER, m_slideAnimTime)
    DDX_Control(pDX, IDC_BT_ANIM_PLAY, m_btAnimPlay)
    DDX_Control(pDX, IDC_BT_ANIM_STOP, m_btAnimStop)
    DDX_Control(pDX, IDC_ED_SPEED, m_edAnimSpeed)
    DDX_Control(pDX, IDC_SPIN_ANIM_SPEED, m_spinAnimSpeed)
    DDX_Control(pDX, IDC_ED_TIME, m_edAnimTime)
    DDX_Control(pDX, IDC_CB_EVENT, m_cbEvent)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedBtAnimPlay):
        def ON_BN_CLICKED(arg0, OnBnClickedBtAnimStop):
            def ON_NOTIFY(arg0, arg1, OnDeltaposSpinAnimSpeed):
                def ON_EN_CHANGE(arg0, OnEnChangeEdSpeed):
                    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCbEvent):
                        def END_MESSAGE_MAP():


                            # CAnimPlayPane diagnostics

                            # #ifdef _DEBUG  (preprocessor? i barely know her)
                            def AssertValid(self) -> None:
                                CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CAnimPlayPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_BT_ANIM_PLAY, SZ_TOP_LEFT, SZ_TOP_LEFT)
    SetResize(IDC_BT_ANIM_STOP, SZ_TOP_LEFT, SZ_TOP_LEFT)
    SetResize(IDC_SLIDER, SZ_TOP_LEFT, SZ_TOP_RIGHT)
    SetResize(IDC_CB_EVENT, SZ_TOP_RIGHT, SZ_TOP_RIGHT)
    SetResize(IDC_ED_TIME, SZ_TOP_RIGHT, SZ_TOP_RIGHT)
    SetResize(IDC_ED_SPEED, SZ_TOP_RIGHT, SZ_TOP_RIGHT)
    SetResize(IDC_SPIN_ANIM_SPEED, SZ_TOP_RIGHT, SZ_TOP_RIGHT)
    SetResize(IDC_STATIC_X, SZ_TOP_RIGHT, SZ_TOP_RIGHT)

def SetAnimData(self, pCharacter, pAnimData) -> None:
    if not pCharacter or not pAnimData:
        m_pCharacter = None
        m_pAnimData = None
        m_slideAnimTime.SetPos(0)
        m_slideAnimTime.ClearMarker()
        m_edAnimSpeed.SetWindowText("")
        m_edAnimTime.SetWindowText("")

        SetEnable(False)
        GetSafeInstance(CPropertyPane).SetEvent(None, None)
    else:
        m_eAnimPlayPaneState = ANIMPLAYPANE_CHARACTER
        UpdateEventComboBox()

        m_pCharacter = pCharacter
        m_pObject = None
        m_pAnimData = pAnimData

        strAnimSpeed: "CString" = None
        strAnimSpeed.Format("%.1f", m_pCharacter.GetAnimSpeed())
        m_edAnimSpeed.SetWindowText(strAnimSpeed)

        InitMarker()
        SetEnable(True)

        if m_pCharacter.GetAnimUpdate():
            OnBnClickedBtAnimPlay()
        else:
            OnBnClickedBtAnimStop()

def SetTriggerObjectAnimData(self, pObject, pAnimData) -> None:
    if not pObject or not pAnimData:
        return

    m_eAnimPlayPaneState = ANIMPLAYPANE_OBJECT
    UpdateEventComboBox()

    m_pCharacter = None
    m_pObject = pObject
    m_pAnimData = pAnimData

    m_edAnimSpeed.SetWindowText("1.0")

    InitMarker()
    SetEnable(True)

    if pObject.GetPlayAnim():
        OnBnClickedBtAnimPlay()
    else:
        OnBnClickedBtAnimStop()


def SetEnable(self, bEnable) -> None:
    if bEnable:
        bAnimUpdate = False

        match m_eAnimPlayPaneState:
            case ANIMPLAYPANE_CHARACTER:
                bAnimUpdate = m_pCharacter.GetAnimUpdate()
            break
            case ANIMPLAYPANE_OBJECT:
                bAnimUpdate = m_pObject.GetPlayAnim()
            break

        if bAnimUpdate:
            m_btAnimPlay.EnableWindow(False)
            m_btAnimStop.EnableWindow(True)
        else:
            m_btAnimPlay.EnableWindow(True)
            m_btAnimStop.EnableWindow(False)
    else:
        m_btAnimPlay.EnableWindow(False)
        m_btAnimStop.EnableWindow(False)

    m_cbEvent.EnableWindow(bEnable)
    m_slideAnimTime.EnableWindow(bEnable)
    m_spinAnimSpeed.EnableWindow(bEnable)
    m_edAnimSpeed.EnableWindow(bEnable)

def SetAnimTime(self, fCurrentTime, fTotalTime) -> None:
    strAnimTime: "CString" = None
    strAnimTime.Format("%.2f/%.2f", fCurrentTime, fTotalTime)
    m_edAnimTime.SetWindowText(strAnimTime)

    nMax = (fTotalTime * 100.0)
    nValue = (fCurrentTime * 100.0)
    m_slideAnimTime.SetRangeMax(nMax)
    m_slideAnimTime.SetPos(nValue)

def InitMarker(self) -> None:
    if not m_pAnimData:
        return

    GetSafeInstance(CPropertyPane).SetEvent(None, None)

    m_slideAnimTime.ClearMarker()

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            m_pCharacter.Update(0.1)
        SetAnimTime(m_pCharacter.GetBaseCurrentAnimTime(), m_pCharacter.GetBaseDurationAnimTime())
        m_pAnimData.fPlayTime = m_pCharacter.GetBaseDurationAnimTime()  # 애니메이션 리소스가 바뀌는 경우가 있다. 그럴때를 대비해서 Play시에 시간을 업데이트한다.
        break
        case ANIMPLAYPANE_OBJECT:
            #m_pObject->Update(0.1f);
            SetAnimTime(m_pObject.GetBaseCurrentAnimTime(), m_pObject.GetBaseDurationAnimTime())
        m_pAnimData.fPlayTime = m_pObject.GetBaseDurationAnimTime()
        break

    for i in range(0, m_pAnimData.vecAnimEvent.size()):
        pAnim = m_pAnimData.vecAnimEvent[i]
        if pAnim.fTime > 0.0:
            nPos = TimeToPos(pAnim.fTime)
            m_slideAnimTime.AddMarker(nPos, pAnim)

def Update(self) -> None:
    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            if m_pCharacter and m_pCharacter.GetAnimUpdate():
                SetAnimTime(m_pCharacter.GetBaseCurrentAnimTime(), m_pCharacter.GetBaseDurationAnimTime())
        break
        case ANIMPLAYPANE_OBJECT:
            if m_pObject and m_pObject.GetPlayAnim():
                SetAnimTime(m_pObject.GetBaseCurrentAnimTime(), m_pObject.GetBaseDurationAnimTime())
        break

def OnBnClickedBtAnimPlay(self) -> None:
    if not m_pCharacter and not m_pObject:
        return

    m_btAnimPlay.EnableWindow(False)
    m_btAnimStop.EnableWindow(True)

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            m_pCharacter.SetAnimUpdate(True)
        break
        case ANIMPLAYPANE_OBJECT:
            m_pObject.SetAnimUpdate(True)
        break

def OnBnClickedBtAnimStop(self) -> None:
    if not m_pCharacter and not m_pObject:
        return

    m_btAnimPlay.EnableWindow(True)
    m_btAnimStop.EnableWindow(False)

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            m_pCharacter.SetAnimUpdate(False)
        break
        case ANIMPLAYPANE_OBJECT:
            m_pObject.SetAnimUpdate(False)
        break

def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL":
    match message:
        case EXSM_POS_CHANGED:
            OnSlidePosChanged()
        break
        case EXSM_MARKER_ADD:
            OnSlideMarkerAdd(lParam)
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
        case EXSM_MARKER_COPY:
            OnSlideMarkerCopy()
        break
        case EXSM_MARKER_PASTE:
            OnSlideMarkerPaste()
        break

    return CResizeFormView.OnWndMsg(message, wParam, lParam, pResult)

def OnSlidePosChanged(self) -> None:
    # 슬라이더의 값이 변경되었을때.
    nPos = m_slideAnimTime.GetPos()
    fTime = nPos / 100.0
    sAnimTime: "CString" = None

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            m_pCharacter.SetBaseCurrentAnimTime(fTime)
        sAnimTime.Format("%.2f/%.2f", fTime, m_pCharacter.GetBaseDurationAnimTime())
        break
        case ANIMPLAYPANE_OBJECT:
            m_pObject.SetBaseCurrentAnimTime(fTime)
        sAnimTime.Format("%.2f/%.2f", fTime, m_pObject.GetBaseDurationAnimTime())
        break

    m_edAnimTime.SetWindowText(sAnimTime)

CreateAnimEvent = lambda className: None
{\
pEvent = className(); \
pEvent.fTime = PosToTime(pSliderMarker.m_nPoint);\
m_pAnimData.vecAnimEvent.push_back(pEvent);\
pSliderMarker.m_pAnimEvent = pEvent
\
\

def OnSlideMarkerAdd(self, pSliderMarker) -> None:
    if not pSliderMarker or not m_pAnimData:
        return

    # 데이터가 없는 경우 생성하여 프로퍼티에 추가한다.
    if pSliderMarker.m_pAnimEvent == None:
        match m_slideAnimTime.GetEventMode():
            case EVENT_ANIM_HIT:
                CreateAnimEvent(SEventAnimHit)
            GetSafeInstance(CAttackTypePane).SetAnimEventData(m_pAnimData)
            break
            case EVENT_ANIM_VISUAL_EFFECT:
                CreateAnimEvent(SEventVisualEffect)
            break
            case EVENT_ANIM_VISUAL_SOUND:
                CreateAnimEvent(SEventSound)
            break
            case EVENT_ANIM_FOOT_STEP:
                CreateAnimEvent(SEventFootStep)
            break
            case EVENT_ANIM_WEIGHT_TIME:
                CreateAnimEvent(SEventWeightTime)
            break
            case EVENT_ANIM_TRACE_EFFECT:
                CreateAnimEvent(SEventTrace)
            break
            case EVENT_ANIM_SUB_WEAPON:
                CreateAnimEvent(SEventSubWeapon)
            break
            case EVENT_ANIM_POST_EFFECT:
                CreateAnimEvent(SEventPostEffect)
            break
            case EVENT_ANIM_SUMMON_PET:
                CreateAnimEvent(SEventSummonPet)
            break
            case EVENT_ANIM_TMQ:
                CreateAnimEvent(SEventAnimCinematic)
            break
            case EVENT_ANIM_ALPHA:
                CreateAnimEvent(SEventAlpha)
            break
            case EVENT_ANIM_EXPLOSION:
                CreateAnimEvent(SEventExplosion)
            break
            case EVENT_ANIM_DIRECT:
                CreateAnimEvent(SEventDirect)
            break
            case EVENT_ANIM_COLOR_CHANGE:
                CreateAnimEvent(SEventColorChange)
            break
            case EVENT_ANIM_STRETCH:
                CreateAnimEvent(SEventStretch)
            break
            case EVENT_ANIM_TRIGGER:
                CreateAnimEvent(SEventTrigger)
            break
            case EVENT_ANIM_SKILL_CANCEL:
                if CheckSkillCancel(PosToTime(pSliderMarker.m_nPoint)):
                    CreateAnimEvent(SEventSkillCancel)
            else:
                MessageBox("Skill Cancel Event Must Add After All Hit Event!")
            break

        CModelToolApplication.GetInstance().SetDataChanged()

def OnSlideMarkerSelect(self) -> None:
    # NOTE: AddMarker떄도 이 메소드가 호출된다.

    pSliderMarker = m_slideAnimTime.GetSelectMarker()
    if pSliderMarker and m_pAnimData:
        match m_eAnimPlayPaneState:
            case ANIMPLAYPANE_CHARACTER:
                GetSafeInstance(CPropertyPane).SetEvent(pSliderMarker.m_pAnimEvent, m_pCharacter.GetClump(),True)
            break
            case ANIMPLAYPANE_OBJECT:
                GetSafeInstance(CPropertyPane).SetEvent(pSliderMarker.m_pAnimEvent, m_pObject.GetClump(), True)
            break

def OnSlideMarkerMove(self) -> None:
    # 마커가 움직일때 오른쪽 AttrView의 정보도 갱신하여 준다.
    pSliderMarker = m_slideAnimTime.GetSelectMarker()
    if pSliderMarker and m_pAnimData:
        pSliderMarker.m_pAnimEvent.fTime = PosToTime(pSliderMarker.m_nPoint)
        GetSafeInstance(CPropertyPane).Update()

def OnSlideMarkerChanged(self) -> None:
    # 이동이 완료되었을때 호출된다.
    if m_slideAnimTime.GetEventMode() == EVENT_ANIM_HIT:
        GetSafeInstance(CAttackTypePane).SetAnimEventData(m_pAnimData)

def OnSlideMarkerRemove(self, pRemovedMarker) -> None:
    if pRemovedMarker and m_pAnimData:
        list.iterator it
        for it in range(m_pAnimData.vecAnimEvent.begin(), m_pAnimData.vecAnimEvent.end()):
            pEventAnim = *it
            if pEventAnim and (pEventAnim == pRemovedMarker.m_pAnimEvent):
                # vector에서 삭제한다.
                m_pAnimData.vecAnimEvent.erase(it)
                break

    if m_slideAnimTime.GetEventMode() == EVENT_ANIM_HIT:
        GetSafeInstance(CAttackTypePane).SetAnimEventData(m_pAnimData)

    GetSafeInstance(CPropertyPane).SetEvent(None, None)

def OnSlideMarkerCopy(self) -> None:
    # Hit Event Copy
    pSlideMarker = m_slideAnimTime.GetSelectMarker()
    if pSlideMarker:
        m_pEventClipBoard = pSlideMarker.m_pAnimEvent

def OnSlideMarkerPaste(self) -> None:
    if not m_pEventClipBoard:
        return

    pSlideMarker = m_slideAnimTime.GetSelectMarker()
    if pSlideMarker:
        fOriginTime = pSlideMarker.m_pAnimEvent.fTime

        if pSlideMarker.m_pAnimEvent.eEventID == m_pEventClipBoard.eEventID:
            memcpy(pSlideMarker.m_pAnimEvent, m_pEventClipBoard, GetAnimEventSize(pSlideMarker.m_pAnimEvent.eEventID))

        pSlideMarker.m_pAnimEvent.fTime = fOriginTime

        OnSlideMarkerSelect()

def SetMarkerPos(self, pEventAnim) -> None:
    if not pEventAnim:
        return

    m_slideAnimTime.SetSelectMarkerPos(TimeToPos(pEventAnim.fTime))

def PosToTime(self, nPos) -> "RwReal":
    fTotalTime = 1.0

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            fTotalTime = m_pCharacter.GetBaseDurationAnimTime()
        break
        case ANIMPLAYPANE_OBJECT:
            fTotalTime = m_pObject.GetBaseDurationAnimTime()
        break

    return (nPos / m_slideAnimTime.GetRangeMax()) * fTotalTime

def TimeToPos(self, fTime) -> "int":
    return ((fTime * 100.0) + 0.5)

def OnDeltaposSpinAnimSpeed(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)

    if not m_pCharacter:
        return

    strAnimSpeed: "CString" = None
    m_edAnimSpeed.GetWindowText(strAnimSpeed)
    fAnimSpeed = atof(strAnimSpeed)
    fOffset = 0.1

    if pNMUpDown.iDelta < 0:
        fAnimSpeed += fOffset
    else:
        fAnimSpeed -= fOffset

    if fAnimSpeed < 0.0:
        fAnimSpeed = 0.0

    m_pCharacter.SetAnimSpeed(fAnimSpeed)
    strAnimSpeed.Format("%.1f", fAnimSpeed)
    m_edAnimSpeed.SetWindowText(strAnimSpeed)

    *pResult = 0

def OnEnChangeEdSpeed(self) -> None:
    if not m_pCharacter:
        return

    strAnimSpeed: "CString" = None
    m_edAnimSpeed.GetWindowText(strAnimSpeed)
    fAnimSpeed = atof(strAnimSpeed)
    m_pCharacter.SetAnimSpeed(fAnimSpeed)


def OnCbnSelchangeCbEvent(self) -> None:
    eEventType = m_cbEvent.GetItemData(m_cbEvent.GetCurSel())
    m_slideAnimTime.SetEventMode(eEventType)

    # AttackType Pane은 Hit시에만 표시한다.
    if eEventType == EVENT_ANIM_HIT:
        GetSafeInstance(CAttackTypePane).SetAnimEventData(m_pAnimData)
    else:
        GetSafeInstance(CAttackTypePane).SetAnimEventData(None)

def ChangeAnimPlay(self) -> None:
    if not m_pAnimData:
        return

    bAnimPlay = False

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            bAnimPlay = m_pCharacter.GetAnimUpdate()
        break
        case ANIMPLAYPANE_OBJECT:
            bAnimPlay = m_pObject.GetPlayAnim()
        break

    if bAnimPlay:
        OnBnClickedBtAnimStop()
    else:
        OnBnClickedBtAnimPlay()

def UpdateEventComboBox(self) -> None:
    nSel = m_cbEvent.GetCurSel()
    m_cbEvent.ResetContent()

    match m_eAnimPlayPaneState:
        case ANIMPLAYPANE_CHARACTER:
            m_cbEvent.AddString("Hit")
        m_cbEvent.AddString("Effect")
        m_cbEvent.AddString("Sound")
        m_cbEvent.AddString("FootStep")
        m_cbEvent.AddString("WeightTime")
        m_cbEvent.AddString("TraceEvent")
        m_cbEvent.AddString("SubWeapon")
        m_cbEvent.AddString("PostEffect")
        m_cbEvent.AddString("SummonPet")
        m_cbEvent.AddString("Alpha Fade")
        m_cbEvent.AddString("Direct Event")
        m_cbEvent.AddString("Color Change")
        m_cbEvent.AddString("Stretch Bone")
        m_cbEvent.AddString("Trigger")
        m_cbEvent.AddString("Skill Cancel")

        m_cbEvent.SetItemData(0, EVENT_ANIM_HIT)
        m_cbEvent.SetItemData(1, EVENT_ANIM_VISUAL_EFFECT)
        m_cbEvent.SetItemData(2, EVENT_ANIM_VISUAL_SOUND)
        m_cbEvent.SetItemData(3, EVENT_ANIM_FOOT_STEP)
        m_cbEvent.SetItemData(4, EVENT_ANIM_WEIGHT_TIME)
        m_cbEvent.SetItemData(5, EVENT_ANIM_TRACE_EFFECT)
        m_cbEvent.SetItemData(6, EVENT_ANIM_SUB_WEAPON)
        m_cbEvent.SetItemData(7, EVENT_ANIM_POST_EFFECT)
        m_cbEvent.SetItemData(8, EVENT_ANIM_SUMMON_PET)
        m_cbEvent.SetItemData(9, EVENT_ANIM_ALPHA)
        m_cbEvent.SetItemData(10, EVENT_ANIM_DIRECT)
        m_cbEvent.SetItemData(11, EVENT_ANIM_COLOR_CHANGE)
        m_cbEvent.SetItemData(12, EVENT_ANIM_STRETCH)
        m_cbEvent.SetItemData(13, EVENT_ANIM_TRIGGER)
        m_cbEvent.SetItemData(14, EVENT_ANIM_SKILL_CANCEL)
        break
        case ANIMPLAYPANE_OBJECT:
            m_cbEvent.AddString("Effect")
        m_cbEvent.AddString("Sound")
        m_cbEvent.AddString("TMQ Event")
        m_cbEvent.AddString("Alpha Fade")
        m_cbEvent.AddString("Explosion Camera")

        m_cbEvent.SetItemData(0, EVENT_ANIM_VISUAL_EFFECT)
        m_cbEvent.SetItemData(1, EVENT_ANIM_VISUAL_SOUND)
        m_cbEvent.SetItemData(2, EVENT_ANIM_TMQ)
        m_cbEvent.SetItemData(3, EVENT_ANIM_ALPHA)
        m_cbEvent.SetItemData(4, EVENT_ANIM_EXPLOSION)
        if nSel > 4:
            nSel = 0
        break

    m_cbEvent.SetCurSel(nSel)
    m_slideAnimTime.SetEventMode(m_cbEvent.GetItemData(nSel))

#
# 스킬 캔슬 이벤트 이후에는 Hit Event가 있으면 안된다. 이것을 체크한다.
# \param fTime 스킬 캔슬 이벤트 타임
def CheckSkillCancel(self, fTime) -> "RwBool":
    if not m_pAnimData:
        return False

    for each(SEventAnim* pAnimEvent in m_pAnimData.vecAnimEvent)
        if pAnimEvent.eEventID == EVENT_ANIM_HIT and pAnimEvent.fTime > fTime:
            return False

    return True
