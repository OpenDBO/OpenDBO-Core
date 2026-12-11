# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EnemyPropertyDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/EnemyPropertyDialog.cpp` (356 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EnemyPropertyDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from EnemyPropertyDialog import *  # noqa: F403 (it is fine)
from ..enemypropertydialog import *  # noqa: F403 (it is fine)

from VenusEventEnemy import *  # noqa: F403 (it is fine)
from VenusPlayerEventManager import *  # noqa: F403 (it is fine)
from VenusPropertyContainer import *  # noqa: F403 (it is fine)

# CEnemyPropertyDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CEnemyPropertyDialog::IDD, pParent)
        m_Initialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            def ON_WM_TIMER():
                def END_MESSAGE_MAP():


                    # CEnemyPropertyDialog 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        # TODO:  여기에 추가 초기화 작업을 추가합니다.
                        dwStyle: "DWORD" = None
                        rc: "CRect" = None
                        dwStyle = WS_CHILD|WS_VISIBLE|PTS_NOTIFY

                        # Init the control's size to cover the entire client area
                        pPropertyStaticWindow = GetDlgItem(IDC_PROPERTY_STATIC)
                        if pPropertyStaticWindow:
                            pPropertyStaticWindow.GetWindowRect(rc)
                            self.ScreenToClient( rc )

                        # Create CPropTree control
                        m_PropertyTree.Create(dwStyle, rc, self, IDC_PROPERTY_STATIC)

                        pRoot: "CPropTreeItem" = None
                        pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
                        pRoot.SetLabelText(_T("No selected"))

                        ResetProperties()

                        m_Initialized = True
                        return True  # return TRUE unless you set the focus to a control
                        # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_Initialized:
        pPropertyStaticWindow = GetDlgItem(IDC_PROPERTY_STATIC)
        if pPropertyStaticWindow:
            rc: "CRect" = None
            pPropertyStaticWindow.GetWindowRect(rc)
            self.ScreenToClient( rc )
            rc.right = rc.left + cx - 10
            pPropertyStaticWindow.MoveWindow( rc.left, rc.top, cx-2,rc.bottom-rc.top )

            if .IsWindow(m_PropertyTree.GetSafeHwnd()):
                m_PropertyTree.MoveWindow( rc )

def OnTimer(self, nIDEvent) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    KillTimer(nIDEvent)

    match nIDEvent:
        case TIME_TYPE_RESET_PROPERTIES:
            ResetProperties()
        break

    CDialog.OnTimer(nIDEvent)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
    return CDialog.PreTranslateMessage(pMsg)


#------------------------------------------------------------------
#	FuncName	: SetProperties
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetProperties(self, nCurrentPoint) -> None:
    pEnemy = &CVenusPlayerEventManager.GetInstance().m_EventEmemy

    m_PropertyTree.DeleteAllItems()

    pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
    pRoot.Expand()
    pRoot.SetLabelText("Enemy Properties")

    # ============================================
    # Clump Name
    # ============================================
    pCombo: "CPropTreeItemCombo" = None
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Clump"))
    pCombo.SetInfoText(_T("Clump Name"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    pCombo.SetDropDownHeight(300)

    index = 0
    index = pCombo.AddString(_T("NONE"))
    pCombo.SetItemData(index, None)
    pCombo.SetItemValue(0)

        it: "CNtlResourceFileManager.smdef_Entity.iterator" = None
        for it in range(CVenusPlayerEventManager.GetInstance().m_ClumpFileManager.m_smEntity.begin(), CVenusPlayerEventManager.GetInstance().m_ClumpFileManager.m_smEntity.end()):
            strFileName = (*it).first.c_str()
            index = pCombo.AddString(_T(strFileName.c_str()))
            pCombo.SetItemData(index, (*it).first.c_str())
            if _stricmp(strFileName.c_str(), pEnemy.m_strClumpName.c_str()) == 0:
                pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_CLUMP_NAME)

    # ============================================
    # Idle Animation Name
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Animation"))
    pCombo.SetInfoText(_T("Animation Name"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    pCombo.SetDropDownHeight(300)

    index = 0
    index = pCombo.AddString(_T("NONE"))
    pCombo.SetItemData(index, None)
    pCombo.SetItemValue(0)

        strClumpName = [None] * MAX_PATH  # was RwChar[MAX_PATH]
        memset(strClumpName, 0, MAX_PATH)
        if not pEnemy.m_strClumpName.empty():
            strcpy(strClumpName, pEnemy.m_strClumpName.c_str())
            strClumpName[pEnemy.m_strClumpName.size() - 4] = '\0'

            it: "CNtlResourceFileManager.smdef_Entity.iterator" = None
            for it in range(CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.m_smEntity.begin(), CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.m_smEntity.end()):
                strFileName = (*it).first.c_str()
                if strstr(strFileName.c_str(), strClumpName) != None:
                    index = pCombo.AddString(_T(strFileName.c_str()))
                    pCombo.SetItemData(index, (*it).first.c_str())
                    if _stricmp(strFileName.c_str(), pEnemy.m_strIdleAnimationName.c_str()) == 0:
                        pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_IDLE_ANIMATION_NAME)

    # ============================================
    # Damage Animation Name
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Animation"))
    pCombo.SetInfoText(_T("Animation Name"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    pCombo.SetDropDownHeight(300)

    index = 0
    index = pCombo.AddString(_T("NONE"))
    pCombo.SetItemData(index, None)
    pCombo.SetItemValue(0)

        strClumpName = [None] * MAX_PATH  # was RwChar[MAX_PATH]
        memset(strClumpName, 0, MAX_PATH)
        if not pEnemy.m_strClumpName.empty():
            strcpy(strClumpName, pEnemy.m_strClumpName.c_str())
            strClumpName[pEnemy.m_strClumpName.size() - 4] = '\0'

            it: "CNtlResourceFileManager.smdef_Entity.iterator" = None
            for it in range(CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.m_smEntity.begin(), CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.m_smEntity.end()):
                strFileName = (*it).first.c_str()
                if strstr(strFileName.c_str(), strClumpName) != None:
                    index = pCombo.AddString(_T(strFileName.c_str()))
                    pCombo.SetItemData(index, (*it).first.c_str())
                    if _stricmp(strFileName.c_str(), pEnemy.m_strDamageAnimationName.c_str()) == 0:
                        pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_DAMAGE_ANIMATION_NAME)

    # ============================================
    # Effect Name
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Effect"))
    pCombo.SetInfoText(_T("Effect Name"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST|CBS_SORT)
    pCombo.SetDropDownHeight(300)

    index = pCombo.AddString(_T("_NONE"))
    pCombo.SetItemData(index, None)
    pCombo.SetItemValue(0)

    it: "CVenusPropertyContainer.svdef_Property.iterator" = None
    for it in range(CVenusPropertyContainer.GetInstance().m_svEffectProperty.begin(), CVenusPropertyContainer.GetInstance().m_svEffectProperty.end()):
        pProperty = (*it)
        index = pCombo.AddString(_T(pProperty.GetName()))
        pCombo.SetItemData(index, pProperty)
        if _stricmp(pProperty.GetName(), pEnemy.m_strEffectName.c_str()) == 0:
            pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_EFFECT_NAME)


def OnItemChanged(self, pNotifyStruct, plResult) -> None:
    pNMPropTree = pNotifyStruct

    if pNMPropTree.pItem:
        ApplyProperties(pNMPropTree.pItem)
        pEnemy = &CVenusPlayerEventManager.GetInstance().m_EventEmemy
        pEnemy.CreateResource()
    *plResult = 0

def ApplyProperties(self, pItem) -> None:
    pEnemy = &CVenusPlayerEventManager.GetInstance().m_EventEmemy
    match pItem.GetCtrlID():
        case _PROPERTY_CONTROL_CLUMP_NAME:
            if pItem.GetItemValue() != None:
                strFileName = pItem.GetItemValue()
                NTL_ASSERTE(CVenusPlayerEventManager.GetInstance().m_ClumpFileManager.IsFile(strFileName.c_str()))
                pEnemy.m_strClumpName = strFileName.c_str()
            else:
                pEnemy.m_strClumpName.clear()
            # Clump가 변경되면 m_nCurrentNode를 초기화 해 준다
            pEnemy.m_strIdleAnimationName.clear()
            pEnemy.m_strDamageAnimationName.clear()
            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
        break
        case _PROPERTY_CONTROL_IDLE_ANIMATION_NAME:
            if pItem.GetItemValue() != None:
                strFileName = pItem.GetItemValue()
                NTL_ASSERTE(CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.IsFile(strFileName.c_str()))
                pEnemy.m_strIdleAnimationName = strFileName.c_str()
            else:
                pEnemy.m_strIdleAnimationName.clear()
        break
        case _PROPERTY_CONTROL_DAMAGE_ANIMATION_NAME:
            if pItem.GetItemValue() != None:
                strFileName = pItem.GetItemValue()
                NTL_ASSERTE(CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.IsFile(strFileName.c_str()))
                pEnemy.m_strDamageAnimationName = strFileName.c_str()
            else:
                pEnemy.m_strDamageAnimationName.clear()
        break
        case _PROPERTY_CONTROL_EFFECT_NAME:
            if pItem.GetItemValue() != None:
                pProperty = pItem.GetItemValue()
                pEnemy.m_strEffectName = pProperty.GetName()
            else:
                pEnemy.m_strEffectName.clear()
        break
