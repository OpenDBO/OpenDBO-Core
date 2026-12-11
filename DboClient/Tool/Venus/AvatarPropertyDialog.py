# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/AvatarPropertyDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/AvatarPropertyDialog.cpp` (651 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AvatarPropertyDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from AvatarPropertyDialog import *  # noqa: F403 (it is fine)
from ..avatarpropertydialog import *  # noqa: F403 (it is fine)

from EventLayer import *  # noqa: F403 (it is fine)

from VenusPropertyContainer import *  # noqa: F403 (it is fine)
from ..venusplayereventmanager import *  # noqa: F403 (it is fine)

from VenusConfig import *  # noqa: F403 (it is fine)
from StringManager import *  # noqa: F403 (it is fine)


# CAvatarPropertyDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CAvatarPropertyDialog::IDD, pParent)
        def m_strCurrentTime(_T) -> ",":
            def m_strMaxTime(_T) -> ",":
                def m_strBallSpeed(_T) -> ",":
                    def m_strTargetDistance(_T) -> ",":
                        m_Initialized = False
                        m_nCurrentPoint = 0

def __del__(self):
    m_PropertyTree.DeleteAllItems()

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ANIMATION_TIME, m_AnimationSlider)
    DDX_Text(pDX, IDC_CURRENT_TIME, m_strCurrentTime)
    DDX_Text(pDX, IDC_LAST_TIME, m_strMaxTime)
    DDX_Text(pDX, IDC_BALL_SPEED, m_strBallSpeed)
    DDX_Text(pDX, IDC_BALL_LIFETIME, m_strTargetDistance)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            def ON_WM_TIMER():
                def ON_EN_KILLFOCUS(arg0, arg1):
                    def ON_EN_KILLFOCUS(arg0, arg1):
                        def ON_EN_CHANGE(arg0, arg1):
                            def ON_EN_CHANGE(arg0, arg1):
                                def END_MESSAGE_MAP():


                                    # CAvatarPropertyDialog 메시지 처리기입니다.

                                    def OnInitDialog(self) -> "BOOL":
                                        CDialog.OnInitDialog()

                                        # TODO:  여기에 추가 초기화 작업을 추가합니다.
                                        m_AnimationSlider.SetRange(1, 50)
                                        m_AnimationSlider.SetTic(10)
                                        m_AnimationSlider.SetTicFreq(5)
                                        m_AnimationSlider.SetPos(0)


                                        dwStyle: "DWORD" = None
                                        rc: "CRect" = None
                                        dwStyle = WS_CHILD|WS_VISIBLE|PTS_NOTIFY

                                        # Init the control's size to cover the entire client area
                                        pPropertyStaticWindow = GetDlgItem(IDC_PROPERTY_STATIC)
                                        if pPropertyStaticWindow:
                                            pPropertyStaticWindow.GetWindowRect(rc)
                                            self.ScreenToClient( rc )

                                        BuildData()


                                        # Create CPropTree control
                                        m_PropertyTree.Create(dwStyle, rc, self, IDC_PROPERTY_STATIC)

                                        pRoot: "CPropTreeItem" = None
                                        pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
                                        pRoot.SetLabelText(_T("No selected"))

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

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            if self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_BALL_SPEED).GetSafeHwnd():
                CVenusConfig.GetInstance().m_fEventBallSpeed = atof(m_strBallSpeed)
            elif self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_BALL_LIFETIME).GetSafeHwnd():
                fDistance = atof(m_strTargetDistance)
                fSpeed = atof(m_strBallSpeed)
                CVenusConfig.GetInstance().m_fEventBallLifeTime = fDistance / fSpeed
        if pMsg.wParam == VK_RETURN:
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
    return CDialog.PreTranslateMessage(pMsg)

def OnTimer(self, nIDEvent) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    KillTimer(nIDEvent)

    match nIDEvent:
        case TIME_TYPE_RESET_PROPERTIES:
            ResetProperties(m_nCurrentPoint)
        break
        case TIME_TYPE_EVENT_NAME:
            if CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent != None:
                pView = gGetEditLayer(EDIT_LAYER_EVENT)
                pView.ResetTreeItemName(CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent.GetName())
        break

    CDialog.OnTimer(nIDEvent)


#------------------------------------------------------------------
#	FuncName	: SetProperties
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetProperties(self, nCurrentPoint) -> None:
    m_nCurrentPoint = nCurrentPoint

    pAvatar = None
    if CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent != None:
        pAvatar = CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent.m_Avatar

    m_PropertyTree.DeleteAllItems()
    if pAvatar == None:
        return


    pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
    pRoot.Expand()
    pRoot.SetLabelText("Avatar Properties")

    # ============================================
    # Name
    # ============================================
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Name"))
    pEdit.SetInfoText(_T("Player Event Name"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatText)
    pEdit.SetItemValue(CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent.GetName())
    pEdit.SetCtrlID(_PROPERTY_CONTROL_EVENT_NAME)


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
            if _stricmp(strFileName.c_str(), pAvatar.GetClumpName().c_str()) == 0:
                pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_CLUMP_NAME)

    # ============================================
    # Animation Name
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
        if not pAvatar.GetClumpName().empty():
            strcpy(strClumpName, pAvatar.GetClumpName().c_str())
            strClumpName[pAvatar.GetClumpName().size() - 4] = '\0'

            it: "CNtlResourceFileManager.smdef_Entity.iterator" = None
            for it in range(CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.m_smEntity.begin(), CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.m_smEntity.end()):
                strFileName = (*it).first.c_str()
                if strstr(strFileName.c_str(), strClumpName) != None:
                    index = pCombo.AddString(_T(strFileName.c_str()))
                    pCombo.SetItemData(index, (*it).first.c_str())
                    if _stricmp(strFileName.c_str(), pAvatar.GetAnimationName().c_str()) == 0:
                        pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_ANIMATION_NAME)

    # ============================================
    # Num Count
    # ============================================
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatNumber)
    pEdit.SetLabelText(_T("Event Count"))
    pEdit.SetInfoText(_T("Event Count"))
    pEdit.SetItemValue(pAvatar.GetEventVector().size())
    pEdit.SetCtrlID(_PROPERTY_CONTROL_NUM_COUNT)

    # ============================================
    # Current Index
    # ============================================
    strPropertiesTitle: "CString" = None
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Current Index"))
    pCombo.SetInfoText(_T("Current Index"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    for i in range(0, pAvatar.GetEventVector().size()):
        strPropertiesTitle.Format(_T("List %02d"), i)
        pCombo.AddString(_T(strPropertiesTitle))
        pCombo.SetItemData(i, i)
    pCombo.SetItemValue(m_nCurrentPoint)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_CURRENT_INDEX)
    NTL_ASSERTE(m_nCurrentPoint < pAvatar.GetEventVector().size())


    # ============================================
    # Effect Name
    # ============================================
    pListRoot = m_PropertyTree.InsertItem(CPropTreeItem(), pRoot)
    pListRoot.Expand()
    pListRoot.SetLabelText(_T("Event List"))

    pEvent = pAvatar.GetEvent(m_nCurrentPoint)
    # ============================================
    # Effect Name
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pListRoot)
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
        if _stricmp(pProperty.GetName(), pEvent.strEffectName.c_str()) == 0:
            pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_EFFECT_NAME)

    # ============================================
    # Bone Name
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pListRoot)
    pCombo.SetLabelText(_T("Bone"))
    pCombo.SetInfoText(_T("Bone Name"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    pCombo.SetDropDownHeight(300)

    index = pCombo.AddString(_T("NONE"))
    pCombo.SetItemData(index, 0)
    pCombo.SetItemValue(0)

    nNumNodes = pAvatar.GetNumNode()
    for i in range(0, nNumNodes):
        strName = pAvatar.GetBoneName(i)
        index = pCombo.AddString(strName)
        pCombo.SetItemData(index, index)
        if i == pEvent.nBoneIndex:
            pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_BONE_INDEX)


    # ============================================
    # Fade In
    # ============================================
    pFadeInRoot = m_PropertyTree.InsertItem(CPropTreeItem(), pListRoot)
    pFadeInRoot.Expand()
    pFadeInRoot.SetLabelText(_T("Fade In"))

    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pFadeInRoot)
    pEdit.SetLabelText(_T("Start"))
    pEdit.SetInfoText(_T("Effect Start Time"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetItemValue((LPARAM)&pEvent.fFadeInTime)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_FADE_IN_TIME)

    # ============================================
    # Fade Out
    # ============================================
    pFadeOutRoot = m_PropertyTree.InsertItem(CPropTreeItem(), pListRoot)
    pFadeOutRoot.Expand()
    pFadeOutRoot.SetLabelText(_T("Fade Out"))

    # ============================================
    # Fade Out Type
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pFadeOutRoot)
    pCombo.SetLabelText(_T("Type"))
    pCombo.SetInfoText(_T("Fade Out Type"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    pCombo.SetDropDownHeight(300)

    strFadeOutType = [ "NONE", "DELETE", "STOP", "BALL", '\0' ]

    for i in range(0, 4):
        index = pCombo.AddString(_T(strFadeOutType[i]))
        pCombo.SetItemData(index, index)
        if i == pEvent.nFadeOutType:
            pCombo.SetItemValue(index)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_FADE_OUT_TYPE)

    # ============================================
    # Fade Out Time
    # ============================================
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pFadeOutRoot)
    pEdit.SetLabelText(_T("End"))
    pEdit.SetInfoText(_T("Effect End Time"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetItemValue((LPARAM)&pEvent.fFadeOutTime)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_FADE_OUT_TIME)



def OnItemChanged(self, pNotifyStruct, plResult) -> None:
    pNMPropTree = pNotifyStruct

    if pNMPropTree.pItem:
        ApplyProperties(pNMPropTree.pItem)
        CVenusPlayerEventManager.GetInstance().SetSelectPlayerEvent(CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent)
    *plResult = 0

def ApplyProperties(self, pItem) -> None:
    pAvatar = None
    if CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent != None:
        pAvatar = CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent.m_Avatar
    if pAvatar == None:
        return

    pEvent = pAvatar.GetEvent(m_nCurrentPoint)

    match pItem.GetCtrlID():
        case _PROPERTY_CONTROL_EVENT_NAME:
            strName = pItem.GetItemValue()
            if strName.empty():
                AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                return

            pSrcPlayerEvent = CVenusPlayerEventManager.GetInstance().GetPlayerEvent(strName.c_str())
            if pSrcPlayerEvent != CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent and pSrcPlayerEvent:
                AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                return

            CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent.SetName(strName.c_str())

            pView = gGetEditLayer(EDIT_LAYER_EVENT)

            # TODO: 이름을 변경할시에 뻑이나서 막아둔다. 막으면 데이터는 변경은 문제없지만 (위에서 처리한다.)
            # List Ctrl의 이름은 변경되지 않는 문제가 있다. 아직 원인을 파악하지 못했다. (2006.08.21 by agebreak)
            #pView->ResetTreeItemName(CVenusPlayerEventManager::GetInstance().m_pSelectPlayerEvent->GetName());
            #
            #			SetTimer(TIME_TYPE_EVENT_NAME, 100, NULL);
        break
        case _PROPERTY_CONTROL_CLUMP_NAME:
            if pItem.GetItemValue() != None:
                strFileName = pItem.GetItemValue()
                NTL_ASSERTE(CVenusPlayerEventManager.GetInstance().m_ClumpFileManager.IsFile(strFileName.c_str()))
                pAvatar.SetClumpName(strFileName)
            else:
                strTemp = ""
                pAvatar.SetClumpName(strTemp)

            # Clump가 변경되면 m_nCurrentNode를 초기화 해 준다
            pAvatar.GetAnimationName().clear()
            pEvent.nBoneIndex = -1
            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
        break
        case _PROPERTY_CONTROL_ANIMATION_NAME:
            if pItem.GetItemValue() != None:
                strFileName = pItem.GetItemValue()
                NTL_ASSERTE(CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.IsFile(strFileName.c_str()))
                pAvatar.SetAnimationName(strFileName)
            else:
                strTemp = ""
                pAvatar.SetAnimationName(strTemp)

            # 애니메이션이 변경되면 m_nCurrentNode를 초기화 해 준다
            pEvent.nBoneIndex = -1
            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
        break
        case _PROPERTY_CONTROL_NUM_COUNT:
            nNumCount = pItem.GetItemValue()
            if nNumCount <= 0:
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                break

            if nNumCount > pAvatar.GetEventVector().size():
                nPlus = nNumCount - pAvatar.GetEventVector().size()
                for i in range(0, nPlus):
                    pEvent = NTL_NEW CVenusPlayer.EVENT
                    pAvatar.InitializeEvent(pEvent)
                    pAvatar.GetEventVector().push_back(pEvent)
            elif nNumCount < pAvatar.GetEventVector().size():
                svTempEvent: "CVenusPlayer.svdef_EVENT" = None
                it: "CVenusPlayer.svdef_EVENT.iterator" = None
                for it in range(pAvatar.GetEventVector().begin(), pAvatar.GetEventVector().end()):
                    svTempEvent.push_back(*it)

                pAvatar.GetEventVector().clear()

                i = 0
                for it in range(svTempEvent.begin(), svTempEvent.end()):
                    if i < nNumCount:
                        pAvatar.GetEventVector().push_back(*it)
                    else:
                        NTL_DELETE(*it)
                    i += 1
                svTempEvent.clear()

            if m_nCurrentPoint >= pAvatar.GetEventVector().size():
                m_nCurrentPoint = 0

            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
        break
        case _PROPERTY_CONTROL_CURRENT_INDEX:
            m_nCurrentPoint = pItem.GetItemValue()
            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
        break
        case _PROPERTY_CONTROL_EFFECT_NAME:
            if pItem.GetItemValue() != None:
                pProperty = pItem.GetItemValue()
                pEvent.strEffectName = pProperty.GetName()
            else:
                pEvent.strEffectName.clear()
        break
        case _PROPERTY_CONTROL_BONE_INDEX:
            pEvent.nBoneIndex = pItem.GetItemValue() - 1
        break
        case _PROPERTY_CONTROL_FADE_IN_TIME:
            pEvent.fFadeInTime = *pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_FADE_OUT_TYPE:
            pEvent.nFadeOutType = pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_FADE_OUT_TIME:
            pEvent.fFadeOutTime = *pItem.GetItemValue()
        break

def ResetAnimationTime(self, fCurrentTime, nMaxTime) -> None:
    m_AnimationSlider.SetRange(0, nMaxTime)
    m_AnimationSlider.SetTicFreq(nMaxTime / 20)
    m_AnimationSlider.SetPos((fCurrentTime*1000.))

    m_strCurrentTime.Format("%d", (fCurrentTime*1000.))
    m_strMaxTime.Format("%d", nMaxTime)

    UpdateData(False)
def OnEnKillfocusBallLifetime(self) -> None:
    fDistance = atof(m_strTargetDistance)
    fSpeed = atof(m_strBallSpeed)
    CVenusConfig.GetInstance().m_fEventBallLifeTime = fDistance / fSpeed

def OnEnKillfocusBallSpeed(self) -> None:
    CVenusConfig.GetInstance().m_fEventBallSpeed = atof(m_strBallSpeed)

def OnEnChangeBallLifetime(self) -> None:
    UpdateData(True)

def OnEnChangeBallSpeed(self) -> None:
    UpdateData(True)

def BuildData(self) -> None:
    m_strBallSpeed.Format("%f", CVenusConfig.GetInstance().m_fEventBallSpeed)
    m_strTargetDistance.Format("%f", CVenusConfig.GetInstance().m_fEventBallSpeed * CVenusConfig.GetInstance().m_fEventBallLifeTime)
    UpdateData(False)
