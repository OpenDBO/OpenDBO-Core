# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/AnimSetPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/AnimSetPane.cpp` (580 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimSetPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from AttackTypePane import *  # noqa: F403 (it is fine)
from AnimPlayPane import *  # noqa: F403 (it is fine)
from AnimSetPane import *  # noqa: F403 (it is fine)
from BoneEditPane import *  # noqa: F403 (it is fine)
from VehicleViewPane import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)

CAnimSetPane* CAnimSetPane.m_pInstance = None
# CAnimSetPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CAnimSetPane::IDD)
        m_pInstance = self

        m_pCharacter = None
        m_pItem = None
        m_pAnimTable = None
        m_pObject = None
        m_eAnimSetMode = ANIMSET_CHARACTER

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CB_ANIM_SET, m_cbAnimSet)
    DDX_Control(pDX, IDC_LT_ANIM_ITEM, m_ltAnimItem)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCbAnimSet):
        def ON_NOTIFY(arg0, arg1, OnLvnItemchangedLtAnimItem):
            def ON_NOTIFY(arg0, arg1, OnNMRclickLtAnimItem):
                def ON_COMMAND(arg0, OnMenuAnimSet):
                    def ON_COMMAND(arg0, OnMenuAnimDelete):
                        def END_MESSAGE_MAP():


                            # CAnimSetPane diagnostics

                            # #ifdef _DEBUG  (preprocessor? i barely know her)
                            def AssertValid(self) -> None:
                                CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CAnimSetPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_STATIC_GROUP, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CB_ANIM_SET, SZ_TOP_LEFT, SZ_TOP_RIGHT)
    SetResize(IDC_LT_ANIM_ITEM, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)

    m_ltAnimItem.SetExtendedStyle(m_ltAnimItem.GetExtendedStyle() | LVS_EX_FULLROWSELECT | LVS_EX_ONECLICKACTIVATE | LVS_EX_UNDERLINEHOT)
    m_ltAnimItem.InsertColumn(0, "ID", 0, 30, 0)
    m_ltAnimItem.InsertColumn(1, "Anim Name", 0, 160, 1)
    m_ltAnimItem.InsertColumn(2, "Anim File", 0, 110, 2)

def SetModel(self, pModel) -> None:
    if pModel == None:
        m_pCharacter = None
        m_pItem = None
        SetEnable(False)

        m_ltAnimItem.DeleteAllItems()
    else:
        SetEnable(True)

        match pModel.GetClassType():
            case PLENTITY_CHARACTER:
                if m_pCharacter == pModel:
                    return

                # 기존 애니메이션은 정지 시킨다.
                if m_pCharacter:
                    m_pCharacter.SetAnimUpdate(False)

                m_pCharacter = pModel
                m_pItem = None
                m_pObject = None

                m_pAnimTable = m_pCharacter.GetProperty().GetAnimTable()

                # Animation Set을 초기화한다.
                nPrevSel = m_cbAnimSet.GetCurSel()
                if nPrevSel < 0:
                    nPrevSel = 0

                m_cbAnimSet.ResetContent()

                if CModelToolApplication.GetInstance().GetAppMode() == MT_MODE_VEHICLE:
                    # 탈것용 Anim Set
                    m_cbAnimSet.AddString("Vehicle Animation Set")
                    m_cbAnimSet.SetCurSel(0)
                    m_eAnimSetMode = ANIMSET_VEHICLE
                else:
                    m_cbAnimSet.InsertString(COMMON_ANIM_SET, "Common Animation Set")
                    m_cbAnimSet.InsertString(ATTACK_ANIM_SET, "Attack Animation Set")
                    m_cbAnimSet.InsertString(BATTLE_ANIM_SET, "Battle Animation Set")
                    m_cbAnimSet.InsertString(SKILL_ANIM_SET, "Skill Animation Set")
                    m_cbAnimSet.InsertString(HTB_ANIM_SET, "HTB Animation Set")
                    m_cbAnimSet.InsertString(SOCIAL_ANIM_SET, "Social Animation Set")
                    m_cbAnimSet.InsertString(TRIGGER_ANIM_SET, "Trigger Animation Set")
                    m_cbAnimSet.InsertString(TRANSFORM_ANIM_SET, "Transform Animation Set")
                    m_cbAnimSet.InsertString(VEHICLE_SRP1_ANIM_SET, "Vehicle SRP 1")
                    m_cbAnimSet.InsertString(VEHICLE_SRP2_ANIM_SET, "Vehicle SRP 2")
                    m_cbAnimSet.InsertString(ITEM_USE_ANIM_SET, "Item Use Animation Set")
                    m_cbAnimSet.SetCurSel(nPrevSel)
                    m_eAnimSetMode = ANIMSET_CHARACTER
            break
            case PLENTITY_ITEM:
                if m_pItem == pModel:
                    return

            m_pItem = pModel
            m_pCharacter = None
            m_pObject = None

            m_pAnimTable = m_pItem.GetProperty().GetAnimTable()
            m_eAnimSetMode = ANIMSET_ITEM

            m_cbAnimSet.ResetContent()
            m_cbAnimSet.AddString("Item Animation Set")
            m_cbAnimSet.SetCurSel(0)
            break
            case PLENTITY_OBJECT:
                if m_pObject == pModel:
                    return

            m_pObject = pModel
            m_pCharacter = None
            m_pItem = None

            m_pAnimTable = m_pObject.GetProperty().GetAnimTable()
            m_eAnimSetMode = ANIMSET_OBJECT

            m_cbAnimSet.ResetContent()
            m_cbAnimSet.AddString("Trigger Object Animation Set")
            m_cbAnimSet.SetCurSel(0)
            break

        OnCbnSelchangeCbAnimSet()

def SetEnable(self, bEnable) -> None:
    m_cbAnimSet.EnableWindow(bEnable)
    m_ltAnimItem.EnableWindow(bEnable)

def OnCbnSelchangeCbAnimSet(self) -> None:
    # 콤보박스가 변경되었을때, 리스트의 아이템 항목을 변경한다.
    USES_CONVERSION

    if not m_pAnimTable:
        return

    m_ltAnimItem.DeleteAllItems()

    nIndex = m_cbAnimSet.GetCurSel()
    nAnimKeyStart = 0
    nCount = 0
    nAnimKeyEnd = 0

    if m_eAnimSetMode == ANIMSET_CHARACTER:
        match nIndex:
            case COMMON_ANIM_SET:
                nAnimKeyStart = COMMON_ANIMATION_START
            nAnimKeyEnd = COMMON_ANIMATION_END + 1
            break
            case ATTACK_ANIM_SET:
                nAnimKeyStart = ATTACK_ANIMATION_START
            nAnimKeyEnd = ATTACK_ANIMATION_END + 1
            break
            case BATTLE_ANIM_SET:
                nAnimKeyStart = BATTLE_ANIMATION_START
            nAnimKeyEnd = BATTLE_ANIMATION_END + 1
            break
            case HTB_ANIM_SET:
                nAnimKeyStart = HTB_ANIMATION_START
            nAnimKeyEnd = HTB_ANIMATION_END
            break
            case SKILL_ANIM_SET:
                nAnimKeyStart = SKILL_ANIMATION_START
            nAnimKeyEnd = SKILL_ANIMATION_END
            break
            case SOCIAL_ANIM_SET:
                nAnimKeyStart = SOCIAL_ANIMATION_START
            nAnimKeyEnd = SOCIAL_ANIMATION_END + 1
            break
            case TRIGGER_ANIM_SET:
                nAnimKeyStart = PC_TRIGGER_ANIMATION_START
            nAnimKeyEnd = PC_TRIGGER_ANIMATION_END + 1
            break
            case TRANSFORM_ANIM_SET:
                nAnimKeyStart = TRANSFORM_ANIMATION_START
            nAnimKeyEnd = TRANSFORM_ANIMATION_END + 1
            break
            case VEHICLE_SRP1_ANIM_SET:
                nAnimKeyStart = VEHICLE_SRP1_ANIMATION_START
            nAnimKeyEnd = VEHICLE_SRP1_ANIMATION_END + 1
            break
            case VEHICLE_SRP2_ANIM_SET:
                nAnimKeyStart = VEHICLE_SRP2_ANIMATION_START
            nAnimKeyEnd = VEHICLE_SRP2_ANIMATION_END + 1
            break
            case ITEM_USE_ANIM_SET:
                nAnimKeyStart = ITEM_USE_ANIMATION_START
            nAnimKeyEnd = ITEM_USE_ANIMATION_END + 1
            break
            case _:
                NTL_ASSERTFAIL("Animation Set Select Error!")
            break
    elif m_eAnimSetMode == ANIMSET_ITEM:
        match nIndex:
            case ITEM_ANIM_SET:
                nAnimKeyStart = ITEM_ANIMATION_START
            nAnimKeyEnd = ITEM_ANIMATION_END + 1
    elif m_eAnimSetMode == ANIMSET_OBJECT:
        nAnimKeyStart = OBJECT_ANIMATION_START
        nAnimKeyEnd = OBJECT_ANIMATION_END + 1
    elif m_eAnimSetMode == ANIMSET_VEHICLE:
        nAnimKeyStart = VEHICLE_ANIMATION_START
        nAnimKeyEnd = VEHICLE_ANIMATION_END

    for i in range(nAnimKeyStart, nAnimKeyEnd):
        sAnimName = None
        strTempObjectAnimName = ""
        match CModelToolApplication.GetInstance().GetAppMode():
            case MT_MODE_PC:
                sAnimName = m_CharacterPaser.GetPCMatchTable().GetString(i)
            if not sAnimName:
                sAnimName = strTempObjectAnimName
            break
            case MT_MODE_MOB:
                sAnimName = m_CharacterPaser.GetMobMatchTable().GetString(i)
            break
            case MT_MODE_NPC:
                sAnimName = m_CharacterPaser.GetNPCMatchTable().GetString(i)
            break
            case MT_MODE_ITEM:
                sAnimName = m_ItemParser.GetItemMatchTable().GetString(i)
            break
            case MT_MODE_OBJECT:
                sAnimName = strTempObjectAnimName
            break
            case MT_MODE_VEHICLE:
                sAnimName = m_CharacterPaser.GetVehicleTable().GetString(i)
            break

        if sAnimName:
            sAnimID: "CString" = None
            sAnimID.Format("%d ", i)
            m_ltAnimItem.InsertItem(nCount, sAnimID)
            m_ltAnimItem.SetItem(nCount, 1, LVIF_TEXT, (sAnimName.c_str()), 0, 0, 0, 0)

            # 데이터가 있을경우에는 표시한다.
            if m_pAnimTable:
                pAnimData = m_pAnimTable.Get(i)
                if pAnimData and pAnimData.strAnimName.size() > 0:
                    m_ltAnimItem.SetItem(nCount, 2, LVIF_TEXT, (pAnimData.strAnimName.c_str()), 0, 0, 0, 0)
            nCount += 1

def OnLvnItemchangedLtAnimItem(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if not m_pAnimTable:
        return

    USES_CONVERSION
    nOldIndex = -1  # 중복 호출을 막기위한 변수

    nIndex = pNMLV.iItem
    if nIndex == nOldIndex:
        return

    nOldIndex = nIndex

    # 설정된 애니메이션이 있으면, 그 애니메이션으로 애니메이션을 변경한다.

    sAnimFileName = m_ltAnimItem.GetItemText(nIndex, 2)
    if sAnimFileName != "":
        sAnimID = m_ltAnimItem.GetItemText(nIndex, 0)
        uiAnimKey = atof(sAnimID)

        SetAnimData(uiAnimKey)
    else:
        if m_eAnimSetMode == ANIMSET_CHARACTER or m_eAnimSetMode == ANIMSET_VEHICLE:
            m_pCharacter.SetAnimUpdate(False)
        elif m_eAnimSetMode == ANIMSET_ITEM:
            m_pItem.SetAnimUpdate(False)

        # 설정된 애니메이션파일이 없으면 Edit UI를 Disable 시킨다.
        GetSafeInstance(CAttackTypePane).SetAnimEventData(None)
        GetSafeInstance(CAnimPlayPane).SetAnimData(None, None)

    *pResult = 0

def OnNMRclickLtAnimItem(self, pNMHDR, pResult) -> None:
    # 오른쪽 클릭시 팝업메뉴를 뛰운다.
    nIndex = m_ltAnimItem.GetSelectionMark()
    if nIndex >= 0:
        pos: "POINT" = None
        GetCursorPos(pos)
        menuPopup: "CMenu" = None
        menuPopup.LoadMenu(IDR_MENU_POPUP)
        subMenu = menuPopup.GetSubMenu(2)

        # 애니메이션파일 정보의 존재여부에 따라 메뉴를 설정한다.
        sAnimFileName = m_ltAnimItem.GetItemText(nIndex, 2)
        if sAnimFileName == "":
            subMenu.EnableMenuItem(ID_MENU_ANIM_SET, False)
            subMenu.EnableMenuItem(ID_MENU_ANIM_DELETE, True)
        else:
            subMenu.EnableMenuItem(ID_MENU_ANIM_SET, False)
            subMenu.EnableMenuItem(ID_MENU_ANIM_DELETE, False)

        subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, pos.x, pos.y, self)
    *pResult = 0

def OnMenuAnimSet(self) -> None:
    if not m_pAnimTable:
        return

    # 항목에 애니메이션 파일을 설정한다.
    USES_CONVERSION

    nIndex = m_ltAnimItem.GetSelectionMark()

    szOpenFilter = "Animation File (*.anm)|*.anm||"
    CFileDialog fileDlg(True, None, None, OFN_HIDEREADONLY, szOpenFilter)
    if fileDlg.DoModal() == IDOK:
        # 기존에 Anim이 존재하면 없애준다.
        strPrevAnimName = m_ltAnimItem.GetItemText(nIndex, 2)
        if strPrevAnimName != "":
            OnMenuAnimDelete()

        sLoadFilePath = fileDlg.GetPathName()
        sLoadFileName = fileDlg.GetFileName()
        m_ltAnimItem.SetItem(nIndex, 2, LVIF_TEXT, sLoadFileName, 0, 0, 0, 0)

        # 절대경로를 상대경로로 바꾼다.
        strWorkPath = (CModelToolApplication.GetInstance().GetWorkDir())
        strWorkPath = strWorkPath.MakeUpper()
        sLoadFilePath = sLoadFilePath.MakeUpper()
        sLoadFileName = sLoadFileName.MakeUpper()
        sLoadFilePath.Replace(strWorkPath, ".")
        sLoadFilePath.Replace(sLoadFileName, "")
        sAnimFilePath = (sLoadFilePath)

        # property에 애니메이션 파일 정보를 추가한다.
        sAnimID = m_ltAnimItem.GetItemText(nIndex, 0)
        uiAnimKey = atof(sAnimID)

        sAnimFileName = (sLoadFileName)

        # Property에 Anim 폴더 경로를 지정한다. (상대 경로)
        m_pAnimTable.SetAnimPath(sAnimFilePath)
        pAnimData = m_pAnimTable.Add(uiAnimKey, sAnimFileName)
        SetAnimData(uiAnimKey)

        if m_eAnimSetMode == ANIMSET_CHARACTER or m_eAnimSetMode == ANIMSET_VEHICLE:
            # Play Time을 저장한다.
            m_pCharacter.Update(0.1)
            pAnimData.fPlayTime = m_pCharacter.GetBaseDurationAnimTime()

        elif m_eAnimSetMode == ANIMSET_ITEM:
            # Play Time을 저장한다.
            m_pItem.Update(0.1)
            pAnimData.fPlayTime = m_pItem.GetBaseDurationAnimTime()
        elif m_eAnimSetMode == ANIMSET_OBJECT:
            # PlayTime을 저장한다.
            # m_pObject->Update(0.1f);
            pAnimData.fPlayTime = m_pObject.GetBaseDurationAnimTime()

        CModelToolApplication.GetInstance().SetDataChanged()

def OnMenuAnimDelete(self) -> None:
    # 항목에 있는 애니메이션을 삭제한다.
    if not m_pAnimTable:
        return

    USES_CONVERSION

    nIndex = m_ltAnimItem.GetSelectionMark()

    sAnimID = m_ltAnimItem.GetItemText(nIndex, 0)
    uiAnimKey = atof(sAnimID)

    # 프로퍼티의 테이블에서 삭제한다.
    m_pAnimTable.Remove(uiAnimKey)

    # 리스트 목록에서 제거한다.
    m_ltAnimItem.SetItemText(nIndex, 2, "")

    if m_eAnimSetMode == ANIMSET_CHARACTER or m_eAnimSetMode == ANIMSET_VEHICLE:
        m_pCharacter.SetAnimUpdate(False)
    elif m_eAnimSetMode == ANIMSET_OBJECT:
        m_pObject.SetAnimUpdate(False)
    elif m_eAnimSetMode == ANIMSET_ITEM:
        m_pItem.SetAnimUpdate(False)

    GetSafeInstance(CAttackTypePane).SetAnimEventData(None)
    GetSafeInstance(CAnimPlayPane).SetAnimData(None, None)

    CModelToolApplication.GetInstance().SetDataChanged()

def SetAnimData(self, uiKey) -> None:
    if not m_pAnimTable:
        return

    .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())

    pAnimData = m_pAnimTable.Get(uiKey)

    # 애니메이션을 모델에 적용한다.
    if m_eAnimSetMode == ANIMSET_CHARACTER or m_eAnimSetMode == ANIMSET_VEHICLE:
        if not m_pCharacter.SetAnim(uiKey):
            MessageBox("Animation File is Not Exist\n Check Script File (*.xml)", "Anim Error", MB_ICONERROR)
            return


        if pAnimData:
            # 데이터를 AttackType Pane에 적용한다.
            GetSafeInstance(CAttackTypePane).SetAnimEventData(pAnimData)

            #// 애니메이션 플레이 툴뷰를 활성화 시킨다.
            GetSafeInstance(CAnimPlayPane).SetAnimData(m_pCharacter, pAnimData)

            # 프로퍼티를 설정한다.
            GetSafeInstance(CPropertyPane).SetAnimation(pAnimData)

        # 하단뷰의 Bone Edit를 활성화 시킨다.
        GetSafeInstance(CBoneEditPane).SetEnable(True)

        # 탈것의 애니메이션
        if CModelToolApplication.GetInstance().GetAppMode() == MT_MODE_VEHICLE:
            GetSafeInstance(CVehicleViewPane).SetVehicleAnimation(uiKey)

    elif m_eAnimSetMode == ANIMSET_ITEM:
        if not m_pItem.SetAnimation(uiKey):
            MessageBox("Animation File is Not Exist\n Check Script File (*.xml)", "Anim Error", MB_ICONERROR)
            return
    elif m_eAnimSetMode == ANIMSET_OBJECT:
        if m_pObject:
            if not m_pObject.SetTriggerAnimation(uiKey):
                MessageBox("Animation File is Not Exist\n Check Script File (*.xml)", "Anim Error", MB_ICONERROR)
                return

            # 애니메이션 플레이 툴뷰를 활성화 시킨다.
            GetSafeInstance(CAnimPlayPane).SetTriggerObjectAnimData(m_pObject, pAnimData)

            # 프로퍼티를 설정한다.
            GetSafeInstance(CPropertyPane).SetAnimation(pAnimData)
