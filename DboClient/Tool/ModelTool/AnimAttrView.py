# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/AnimAttrView.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/AnimAttrView.cpp` (539 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimAttrView.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from AnimAttrView import *  # noqa: F403 (it is fine)
from AnimToolView import *  # noqa: F403 (it is fine)


CAnimAttrView* CAnimAttrView.m_pInstance = None
# CAnimAttrView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CAnimAttrView::IDD)
        m_pInstance = self

        m_pCharacter = None
        m_pEventAnim = None
        m_pPropHitTime = None
        m_pHitPropRoot = None
        m_pPropTargetBehavior = None
        m_pPropAttackPower = None
        m_pPropHandType = None
        m_pPropBone = None
        m_pPropEffectType = None
        m_pPropLuaID = None
        m_pSoundPropRoot = None
        m_pPropSoundTime = None
        m_pPropSoundFile = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_PROPERTY_FRAME, m_staticFrame)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            def END_MESSAGE_MAP():


                # CAnimAttrView diagnostics

                # #ifdef _DEBUG  (preprocessor? i barely know her)
                def AssertValid(self) -> None:
                    CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CAnimAttrView message handlers

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    # 프로퍼티 윈도우 초기화
    dwStyle: "DWORD" = None
    rc: "CRect" = None
    dwStyle = WS_CHILD|WS_VISIBLE|PTS_NOTIFY

    GetClientRect(rc)

    m_HitPropertyTree.Create(dwStyle, rc, self, IDC_PROPERTY_FRAME)
    m_SoundProperyTree.Create(dwStyle, rc, self, IDC_PROPERTY_FRAME)

    InitHitPropertyItem()  # Hit Event Property 관련 초기화
    InitSoundPropertyItem()  # Sound Event Property 관련 초기화

    SetPropertyMode(MODE_NONE)

def InitHitPropertyItem(self) -> None:
    m_pHitPropRoot = m_HitPropertyTree.InsertItem(CPropTreeItem())
    m_pHitPropRoot.SetLabelText(L"Hit Event Properties")

    # HitTime
    m_pPropHitTime = CPropTreeItemEdit()
    m_HitPropertyTree.InsertItem(m_pPropHitTime, m_pHitPropRoot)
    m_pPropHitTime.SetLabelText(L"Hit Time")
    m_pPropHitTime.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    m_pPropHitTime.SetInfoText(L"Set Hit Time for Hit Event")
    m_pPropHitTime.SetCtrlID(ID_PROP_ITEM_HITTIME)

    # Target Behavior
    m_pPropTargetBehavior = CPropTreeItemCombo()
    m_HitPropertyTree.InsertItem(m_pPropTargetBehavior, m_pHitPropRoot)
    m_pPropTargetBehavior.CreateComboBox(WS_CHILD | WS_VISIBLE | CBS_DROPDOWNLIST)
    m_pPropTargetBehavior.SetLabelText(L"Target Behavior")
    m_pPropTargetBehavior.SetInfoText(L"Select Behavior of Target that for Hit Event")
    m_pPropTargetBehavior.SetCtrlID(ID_PROP_ITEM_TARGETBEHAVIOR)
    m_pPropTargetBehavior.AddString(L"None")  # Add String으로 넣어야만 제대로 작동한다.
    m_pPropTargetBehavior.AddString(L"Push")
    m_pPropTargetBehavior.AddString(L"Toss")
    m_pPropTargetBehavior.AddString(L"Fall Down")
    m_pPropTargetBehavior.AddString(L"Knock Down")
    for i in range(0, 5):
        m_pPropTargetBehavior.SetItemData(i, i)
    m_pPropTargetBehavior.SetCurSel(0)

    # Attack Power
    m_pPropAttackPower = CPropTreeItemCombo()
    m_HitPropertyTree.InsertItem(m_pPropAttackPower, m_pHitPropRoot)
    m_pPropAttackPower.CreateComboBoxBool()
    m_pPropAttackPower.SetLabelText(L"Power Effect")
    m_pPropAttackPower.SetInfoText(L"Set Power Effct for Hit Event")
    m_pPropAttackPower.SetCtrlID(ID_PROP_ITEM_ATTACKPOWER)
    m_pPropAttackPower.SetCurSel(0)

    # Hand Type
    m_pPropHandType = CPropTreeItemCombo()
    m_HitPropertyTree.InsertItem(m_pPropHandType, m_pHitPropRoot)
    m_pPropHandType.CreateComboBox()
    m_pPropHandType.SetLabelText(L"Hand Type")
    m_pPropHandType.SetInfoText(L"Select Hand Type for Hit Event")
    m_pPropHandType.SetCtrlID(ID_PROP_ITEM_HANDTYPE)
    m_pPropHandType.AddString(L"Left Hand")
    m_pPropHandType.AddString(L"Right Hand")
    for i in range(0, 3):
        m_pPropHandType.SetItemData(i, i)
    m_pPropHandType.SetCurSel(0)

    # Bone
    m_pPropBone = CPropTreeItemCombo()
    m_HitPropertyTree.InsertItem(m_pPropBone, m_pHitPropRoot)
    m_pPropBone.CreateComboBox()
    m_pPropBone.SetLabelText(L"Bone")
    m_pPropBone.SetInfoText(L"Select Bone of Model That for Hit Event")
    m_pPropBone.SetCtrlID(ID_PROP_ITEM_BONE)

    # EffectType
    m_pPropEffectType = CPropTreeItemCombo()
    m_HitPropertyTree.InsertItem(m_pPropEffectType, m_pHitPropRoot)
    m_pPropEffectType.CreateComboBox()
    m_pPropEffectType.SetLabelText(L"Effect Type")
    m_pPropEffectType.SetInfoText(L"Select Effect Type for Hit Event")
    m_pPropEffectType.SetCtrlID(ID_PROP_ITEM_EFFECTTYPE)
    SetEffectTypeList()

    # Lua ID
    m_pPropLuaID = CPropTreeItemCombo()
    m_HitPropertyTree.InsertItem(m_pPropLuaID, m_pHitPropRoot)
    m_pPropLuaID.CreateComboBox()
    m_pPropLuaID.SetLabelText(L"Lua ID")
    m_pPropLuaID.SetInfoText(L"Select Lua ID for Hit Event")
    m_pPropLuaID.SetCtrlID(ID_PROP_ITEM_LUAID)
    SetLuaIDList()


    m_pHitPropRoot.Expand()

def InitSoundPropertyItem(self) -> None:
    m_pSoundPropRoot = CPropTreeItem()
    m_SoundProperyTree.InsertItem(m_pSoundPropRoot)
    m_pSoundPropRoot.SetLabelText(L"Sound Event Properties")

    # Sound Time
    m_pPropSoundTime = CPropTreeItemEdit()
    m_SoundProperyTree.InsertItem(m_pPropSoundTime, m_pSoundPropRoot)
    m_pPropSoundTime.SetLabelText(L"Sount Event Time")
    m_pPropSoundTime.SetInfoText(L"Set Play Time for Sound Event")
    m_pPropSoundTime.SetCtrlID(ID_PROP_ITEM_SOUND_TIME)

    # Sound File
    m_pPropSoundFile = CPropTreeItemCombo()
    m_SoundProperyTree.InsertItem(m_pPropSoundFile, m_pSoundPropRoot)
    m_pPropSoundFile.CreateComboBox()
    m_pPropSoundFile.SetLabelText(L"Sound File")
    m_pPropSoundFile.SetInfoText(L"Select Sound Fiel for Sound Event")
    m_pPropSoundFile.SetCtrlID(ID_PROP_ITEM_SOUND_FILE)

    m_pSoundPropRoot.Expand()

def SetPropertyMode(self, ePropertyMode) -> None:
    match ePropertyMode:
        case MODE_NONE:
            m_HitPropertyTree.ShowWindow(SW_HIDE)
        m_SoundProperyTree.ShowWindow(SW_HIDE)
        GetDlgItem(IDC_STATIC).ShowWindow(SW_SHOW)
        break
        case MODE_HIT_EVENT:
            m_HitPropertyTree.ShowWindow(SW_SHOW)
        m_SoundProperyTree.ShowWindow(SW_HIDE)
        GetDlgItem(IDC_STATIC).ShowWindow(SW_HIDE)
        break
        case MODE_SOUND_EVENT:
            m_HitPropertyTree.ShowWindow(SW_HIDE)
        m_SoundProperyTree.ShowWindow(SW_SHOW)
        GetDlgItem(IDC_STATIC).ShowWindow(SW_HIDE)
        break

def SetInit(self, pCharacter, pEventAnim) -> None:
    USES_CONVERSION

    if not pCharacter or not pEventAnim:
        SetPropertyMode(MODE_NONE)
        return

    if m_pCharacter != pCharacter:
        m_pCharacter = pCharacter
        SetBoneList()

    m_pEventAnim = pEventAnim

    # 받은 데이터를 윈도우에 표시한다.
    if pEventAnim.eEventID == EVENT_ANIM_HIT:
        SetPropertyMode(MODE_HIT_EVENT)
        pEventAnimHit = pEventAnim

        m_pPropHitTime.SetItemValue((LPARAM)&pEventAnimHit.fTime)
        m_pPropTargetBehavior.SetCurSel(pEventAnimHit.eTargetBehavior)
        if pEventAnimHit.bPowerEffect:
            m_pPropAttackPower.SetCurSel(1)
        else:
            m_pPropAttackPower.SetCurSel(0)
        m_pPropHandType.SetCurSel(pEventAnimHit.eHandType)

        # 받아온 데이터에 맞게 세팅한다.
        m_pPropBone.SetCurSelText(pEventAnimHit.chBoneName)

        sEffectName = CNtlPLCharacterParser.GetInstance().GetProjEffectTypeTable().GetString(pEventAnimHit.uiProjectileEffectType)
        if sEffectName:
            m_pPropEffectType.SetCurSelText(sEffectName.c_str())
        else:
            m_pPropEffectType.SetCurSel(0)

        pLuaName = CNtlPLCharacterParser.GetInstance().GetEffectLuaIDTable().GetString(pEventAnimHit.uiProjectileEffectType)
        if pLuaName:
            m_pPropLuaID.SetCurSelText(pLuaName.c_str())
        else:
            m_pPropLuaID.SetCurSel(0)

    elif pEventAnim.eEventID == EVENT_ANIM_SOUND:
        SetPropertyMode(MODE_SOUND_EVENT)

    m_HitPropertyTree.Invalidate()

def SetBoneList(self) -> None:
    USES_CONVERSION

    if not m_pCharacter:
        return

    m_pPropBone.ResetContent()


    for i in range(1, m_pCharacter.GetBoneNum()):
        m_pPropBone.AddString(A2W(m_pCharacter.GetBoneName(i)))
        m_pPropBone.SetItemData(i - 1, i - 1)

    m_pPropBone.SetCurSel(0)

def SetLuaIDList(self) -> None:
    USES_CONVERSION

    m_pPropLuaID.ResetContent()

    # 파서로부터 데이터를 가져와서 설정한다.
    nCount = 0
    pMap = CNtlPLCharacterParser.GetInstance().GetEffectLuaIDTable().GetMapKeyToString()
    if pMap:
        it: "KEY_STRING_MAP_ITER" = None
        for it in range(pMap.begin(), pMap.end()):
            sLuaName = it.second
            m_pPropLuaID.AddString(A2W(sLuaName.c_str()))
            m_pPropLuaID.SetItemData(nCount, nCount)
            nCount += 1

    m_pPropLuaID.SetCurSel(0)

def SetEffectTypeList(self) -> None:
    USES_CONVERSION

    m_pPropEffectType.ResetContent()

    # 파서로부터 데이터를 가져와서 설정한다.
    nCount = 0
    pMap = CNtlPLCharacterParser.GetInstance().GetProjEffectTypeTable().GetMapKeyToString()
    if pMap:
        it = pMap.begin()
        while True:  # was: for(; it != pMap->end(); ++it)  TODO(snake): figure out what this loop does
            sEffectName = it.second
            m_pPropEffectType.AddString(A2W(sEffectName.c_str()))
            m_pPropEffectType.SetItemData(nCount, nCount)
            nCount += 1

    m_pPropEffectType.SetCurSel(0)

def SetSoundFileList(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnSize(self, nType, cx, cy) -> None:
    CFormView.OnSize(nType, cx, cy)

    SetScrollSizes(MM_TEXT, CSize(cx, cy))

    rc: "CRect" = None
    GetClientRect(rc)

    m_HitPropertyTree.OnSize(nType, rc.Width(), rc.Height())
    m_SoundProperyTree.OnSize(nType, rc.Width(), rc.Height())

def OnItemChanged(self, pNotifyStruct, plResult) -> None:
    # 프로퍼티 컨트롤의 이벤트 처리 함수
    pNMPropTree = pNotifyStruct

    if pNMPropTree.pItem:
        #ApplyProperties(pNMPropTree->pItem);
        if pNMPropTree.pItem == m_pPropHitTime:
            OnChangeHitTime()
        elif pNMPropTree.pItem == m_pPropTargetBehavior:
            OnChangeBehavior()
        elif pNMPropTree.pItem == m_pPropAttackPower:
            OnChangePowerEffect()
        elif pNMPropTree.pItem == m_pPropHandType:
            OnChangeHandType()
        elif pNMPropTree.pItem == m_pPropBone:
            OnChangeBone()
        elif pNMPropTree.pItem == m_pPropEffectType:
            OnChangeEffectType()
        elif pNMPropTree.pItem == m_pPropLuaID:
            OnChangeLuaID()
        elif pNMPropTree.pItem == m_pPropSoundFile:
            OnChangeSoundFile()
        elif pNMPropTree.pItem == m_pPropSoundTime:
            OnChangeSoundTime()
    *plResult = 0

def OnChangeHitTime(self) -> None:
    if not m_pEventAnim:
        return

    sTime: "CString" = None
    m_pPropHitTime.GetWindowText(sTime)
    m_pEventAnim.fTime = _wtof(sTime)

    # AnimToolView의 마커위치도 변경하여 준다.
    CAnimToolView.GetInstance().SetMarkerPos(m_pEventAnim)


def OnChangeBehavior(self) -> None:
    if not m_pEventAnim:
        return

    pEventAnimHit = m_pEventAnim

    nIndex = m_pPropTargetBehavior.GetCurSel()
    pEventAnimHit.eTargetBehavior = nIndex

def OnChangePowerEffect(self) -> None:
    if not m_pEventAnim:
        return

    pEventAnimHit = m_pEventAnim

    nIndex = m_pPropAttackPower.GetCurSel()
    if nIndex == 0:
        pEventAnimHit.bPowerEffect = False
    else:
        pEventAnimHit.bPowerEffect = True

def OnChangeHandType(self) -> None:
    if not m_pEventAnim:
        return

    pEventAnimHit = m_pEventAnim

    nIndex = m_pPropHandType.GetCurSel()
    if nIndex == 0:
        pEventAnimHit.eHandType = HAND_TYPE_LEFT
    elif nIndex == 1:
        pEventAnimHit.eHandType = HAND_TYPE_RIGHT

def OnChangeBone(self) -> None:
    USES_CONVERSION

    if not m_pEventAnim:
        return

    pEventAnimHit = m_pEventAnim

    sBoneName: "CString" = None
    m_pPropBone.GetWindowText(sBoneName)
    sprintf(pEventAnimHit.chBoneName, "%s", W2A(sBoneName))

def OnChangeEffectType(self) -> None:
    USES_CONVERSION

    if not m_pEventAnim:
        return

    pEventAnimHit = m_pEventAnim

    sEffectName: "CString" = None
    m_pPropEffectType.GetWindowText(sEffectName)
    strEffectName = W2A(sEffectName)
    pEventAnimHit.uiProjectileEffectType = CNtlPLCharacterParser.GetInstance().GetProjEffectTypeTable().GetKey(strEffectName)


def OnChangeLuaID(self) -> None:
    USES_CONVERSION

    if not m_pEventAnim:
        return

    pEventAnimHit = m_pEventAnim
    sLuaName: "CString" = None
    m_pPropLuaID.GetWindowText(sLuaName)
    strLuaName = W2A(sLuaName)

    #by HongHoDong LuaID에 넣어야 합니다.(2006. 5. 18)
    #pEventAnimHit->uiProjectileEffectType = CNtlPLCharacterParser::GetInstance().GetEffectLuaIDTable()->GetKey(strLuaName);
    pEventAnimHit.uiEffectLuaID = CNtlPLCharacterParser.GetInstance().GetEffectLuaIDTable().GetKey(strLuaName)


def OnChangeSoundTime(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnChangeSoundFile(self) -> None:
    pass  # TODO(snake): port the rest of this
