# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/RightToolView.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/RightToolView.cpp` (707 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# RightToolView.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from MTDef import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from RightToolView import *  # noqa: F403 (it is fine)
from BottomToolView import *  # noqa: F403 (it is fine)
from AnimToolView import *  # noqa: F403 (it is fine)
from AnimAttrView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CRightToolView
CRightToolView* CRightToolView.m_Instance = None

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CRightToolView::IDD)
        m_Instance = self
        m_pCharacter = None
        m_pAnimTable = None
        m_nCurrentAnimKey = 0
        m_eAnimSetKind = COMMON_ANIM_SET
        m_pCurrentAnimData = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CB_ANIM_SET, m_cbAnimSet)
    DDX_Control(pDX, IDC_LT_ANIM_ITEM, m_ltAnimItem)
    DDX_Control(pDX, IDC_RA_PHYSICAL, m_raPhysical)
    DDX_Control(pDX, IDC_RA_ENERGY, m_raEnergy);
    DDX_Control(pDX, IDC_LT_ANIM_ITEM2, m_ltUpperAnim)
    DDX_Control(pDX, IDC_ED_DAMAGE00, m_edDamage[0])
    DDX_Control(pDX, IDC_ED_DAMAGE01, m_edDamage[1])
    DDX_Control(pDX, IDC_ED_DAMAGE02, m_edDamage[2])
    DDX_Control(pDX, IDC_ED_DAMAGE03, m_edDamage[3])
    DDX_Control(pDX, IDC_ED_DAMAGE04, m_edDamage[4])
    DDX_Control(pDX, IDC_ED_DAMAGE05, m_edDamage[5])
    DDX_Control(pDX, IDC_ED_DAMAGE06, m_edDamage[6])
    DDX_Control(pDX, IDC_ED_DAMAGE07, m_edDamage[7])
    DDX_Control(pDX, IDC_ED_DAMAGE08, m_edDamage[8])
    DDX_Control(pDX, IDC_ED_DAMAGE09, m_edDamage[9])
    DDX_Control(pDX, IDC_ED_DAMAGE10, m_edDamage[10])
    DDX_Control(pDX, IDC_ED_DAMAGE11, m_edDamage[11])
    DDX_Control(pDX, IDC_ED_DAMAGE12, m_edDamage[12])
    DDX_Control(pDX, IDC_ED_DAMAGE13, m_edDamage[13])
    DDX_Control(pDX, IDC_ED_DAMAGE14, m_edDamage[14])
    DDX_Control(pDX, IDC_ED_DAMAGE15, m_edDamage[15])

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCbAnimSet):
        def ON_NOTIFY(arg0, arg1, OnNMRclickLtAnimItem):
            def ON_COMMAND(arg0, OnMenuAnimSet):
                def ON_COMMAND(arg0, OnMenuAnimDelete):
                    def ON_NOTIFY(arg0, arg1, OnLvnItemchangedLtAnimItem):
                        def ON_BN_CLICKED(arg0, OnBnClickedRaEnergy):
                            def ON_BN_CLICKED(arg0, OnBnClickedRaPhysical):
                                def ON_WM_SIZE():
                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage00):
                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage01):
                                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage02):
                                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage03):
                                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage04):
                                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage05):
                                                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage06):
                                                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage07):
                                                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage08):
                                                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage09):
                                                                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage10):
                                                                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage11):
                                                                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage12):
                                                                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage13):
                                                                                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage14):
                                                                                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage15):
                                                                                                    def END_MESSAGE_MAP():


                                                                                                        # CRightToolView diagnostics

                                                                                                        # #ifdef _DEBUG
                                                                                                        def AssertValid(self) -> None:
                                                                                                            CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CRightToolView message handlers

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    # Animation Set을 초기화한다.
    m_cbAnimSet.InsertString(COMMON_ANIM_SET, L"Common Animation Set")
    m_cbAnimSet.InsertString(ATTACK_ANIM_SET, L"Attack Animation Set")
    m_cbAnimSet.InsertString(BATTLE_ANIM_SET, L"Battle Animation Set")
    m_cbAnimSet.InsertString(SKILL_ANIM_SET, L"Skill Animation Set")

    m_cbAnimSet.SetCurSel(0)

    m_ltAnimItem.SetExtendedStyle(m_ltAnimItem.GetExtendedStyle() | LVS_EX_FULLROWSELECT)
    m_ltAnimItem.InsertColumn(0, L"ID", 0, 30, 0)
    m_ltAnimItem.InsertColumn(1, L"Anim Name", 0, 160, 1)
    m_ltAnimItem.InsertColumn(2, L"Anim File", 0, 110, 2)

    for i in range(0, MAX_HIT_EVENT_COUNT):
        m_vEventAnimHit[i] = None
    # 처음에는 모두 Disable 되어 있다.
    SetEnable(DISABLE_ALL)


def SetInit(self, pCharacter) -> None:
    if pCharacter == None:
        # Anim Edit 기능을 Disable 시킨다.
        SetEnable(DISABLE_ALL)
        return

    m_pCharacter = pCharacter
    m_pAnimTable = pCharacter.GetProperty().GetAnimTable()


    # UI 초기화
    m_cbAnimSet.SetCurSel(0)
    OnCbnSelchangeCbAnimSet()

    # AnimData 초기화
    m_nCurrentAnimKey = 0


def SetEnable(self, eEnable) -> None:
    m_cbAnimSet.EnableWindow(False)
    m_ltAnimItem.EnableWindow(False)
    m_ltUpperAnim.EnableWindow(False)
    m_raPhysical.EnableWindow(False)
    m_raEnergy.EnableWindow(False)
    for i in range(0, MAX_HIT_EVENT_COUNT):
        m_edDamage[i].EnableWindow(False)

    match eEnable:
        case DISABLE_ALL:
            break

        case ENABLE_ANIMSET:
            m_cbAnimSet.EnableWindow(True)
        m_ltAnimItem.EnableWindow(True)
        m_ltUpperAnim.EnableWindow(True)
        break

def SetActiveLeftView(self, eActiveLeftPage) -> None:
    m_eActiveLeftPage = eActiveLeftPage

def OnCbnSelchangeCbAnimSet(self) -> None:
    # 콤보박스가 변경되었을때, 리스트의 아이템 항목을 변경한다.
    USES_CONVERSION

    if not m_pCharacter or not m_pAnimTable:
        return

    m_ltAnimItem.DeleteAllItems()

    nIndex = m_cbAnimSet.GetCurSel()
    nAnimKeyStart = 0
    nCount = 0
    nAnimKenEnd = 0

    match nIndex:
        case COMMON_ANIM_SET:
            nAnimKeyStart = COMMON_ANIMATION_START
        nAnimKenEnd = COMMON_ANIMATION_END
        break
        case ATTACK_ANIM_SET:
            nAnimKeyStart = ATTACK_ANIMATION_START
        nAnimKenEnd = ATTACK_ANIMATION_END
        break
        case BATTLE_ANIM_SET:
            nAnimKeyStart = BATTLE_ANIMATION_START
        nAnimKenEnd = BATTLE_ANIMATION_END
        break
        case SKILL_ANIM_SET:
            nAnimKeyStart = SKILL_ANIMATION_START
        nAnimKenEnd = SKILL_ANIMATION_END
        break

    SetUIStatus(nIndex)
    CAnimAttrView.GetInstance().SetInit(None, None)


    for i in range(nAnimKeyStart, nAnimKenEnd + 1):
        sAnimName = None
        if m_eActiveLeftPage == LEFT_PAGE_PC:
            sAnimName = m_CharacterPaser.GetPCMatchTable().GetString(i)
        elif m_eActiveLeftPage == LEFT_PAGE_MOB:
            sAnimName = m_CharacterPaser.GetMobMatchTable().GetString(i)

        if sAnimName:
            sAnimID: "CString" = None
            sAnimID.Format(L"%d ", i)
            m_ltAnimItem.InsertItem(nCount, sAnimID)
            m_ltAnimItem.SetItem(nCount, 1, LVIF_TEXT, A2W(sAnimName.c_str()), 0, 0, 0, 0)

            # 데이터가 있을경우에는 표시한다.
            if m_pAnimTable:
                pAnimData = m_pAnimTable.Get(i)
                if pAnimData and pAnimData.strAnimName.size() > 0:

                    # 상대 경로를 제거한다.
                    pChar = wcsstr(A2W(pAnimData.strAnimName.c_str()), L"\\")
                    pAnimName: "WCHAR" = None
                    while pChar:
                        pAnimName = pChar + 1
                        pChar = wcsstr(pAnimName, L"\\")

                    m_ltAnimItem.SetItem(nCount, 2, LVIF_TEXT, pAnimName, 0, 0, 0, 0)

            nCount += 1

def SetUIStatus(self, eAnimSet) -> None:
    m_eAnimSetKind = eAnimSet

    if not m_pCurrentAnimData:
        return

    match eAnimSet:
        case COMMON_ANIM_SET:
            for i in range(0, MAX_HIT_EVENT_COUNT):
                # 모두 disable
                m_edDamage[i].EnableWindow(False)
        m_raPhysical.EnableWindow(False)
        m_raEnergy.EnableWindow(False)

        break
        case ATTACK_ANIM_SET:
            m_raPhysical.EnableWindow(True)
        m_raEnergy.EnableWindow(True)
        break
        case BATTLE_ANIM_SET:
            m_raPhysical.EnableWindow(True)
        m_raEnergy.EnableWindow(True)
        break
        case SKILL_ANIM_SET:
            m_raPhysical.EnableWindow(True)
        m_raEnergy.EnableWindow(True)
        break


def OnLvnItemchangedLtAnimItem(self, pNMHDR, pResult) -> None:
    USES_CONVERSION

    pNMLV = LPNMLISTVIEW(pNMHDR)

    # 선택된 아이템이 변경되었을때 그에 맞는 애니메이션을 적용한다.

    nIndex = pNMLV.iItem

    # 설정된 애니메이션이 있으면, 그 애니메이션으로 애니메이션을 변경한다.
    pCharacterProp = m_pCharacter.GetProperty()
    if pCharacterProp:
        sAnimFileName = m_ltAnimItem.GetItemText(nIndex, 2)
        if sAnimFileName != "":
            sAnimID = m_ltAnimItem.GetItemText(nIndex, 0)
            uiAnimKey = _wtoi(sAnimID)

            SetAnimData(uiAnimKey)
        else:
            # 설정된 애니메이션파일이 없으면 Edit UI를 Disable 시킨다.
            SetEnable(ENABLE_ANIMSET)
    *pResult = 0

def OnNMRclickLtAnimItem(self, pNMHDR, pResult) -> None:
    # 오른쪽 클릭시 팝업메뉴를 뛰운다.
    nIndex = m_ltAnimItem.GetSelectionMark()
    if nIndex >= 0:
        pos: "POINT" = None
        GetCursorPos(pos)
        menuPopup: "CMenu" = None
        menuPopup.LoadMenu(IDR_MENU1)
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

def SetAnimData(self, uiKey) -> None:
    if not m_pCharacter or not m_pAnimTable:
        return

    # 애니메이션을 모델에 적용한다.
    m_pCharacter.SetAnim(uiKey)

    if m_nCurrentAnimKey == uiKey:
        SetUIStatus(m_eAnimSetKind)
        return

    m_nCurrentAnimKey = uiKey

    # 데이터들을 UI에 적용한다.
    m_pAnimTable = m_pCharacter.GetProperty().GetAnimTable()
    m_pCurrentAnimData = m_pAnimTable.Get(uiKey)
    if not m_pCurrentAnimData:
        return

    # 하단뷰의 Bone Edit를 활성화 시킨다.
    CBottomToolView.GetInstance().SetBoneEditEnable(True)

    # 애니메이션 플레이 툴뷰를 활성화 시킨다.
    CAnimToolView.GetInstance().SetInit(m_pCharacter, m_pCurrentAnimData)
    CAnimToolView.GetInstance().SetEnable(True)

    # HitEvent Data를 설정한다. (Damage 때문)
    SetAnimEventData(m_pCurrentAnimData)

    SetUIStatus(m_eAnimSetKind)

    # Attack Type
    if m_vEventAnimHit[0]:
        if m_vEventAnimHit[0].eAttackType == ATTACK_TYPE_PHYSICAL:
            m_raPhysical.SetCheck(True)
            m_raEnergy.SetCheck(False)
            OnBnClickedRaPhysical()

        elif m_vEventAnimHit[0].eAttackType == ATTACK_TYPE_ENERGY:
            m_raEnergy.SetCheck(True)
            m_raPhysical.SetCheck(False)
            OnBnClickedRaEnergy()

def SetAnimEventData(self, pAnimData) -> None:
    if not pAnimData:
        return

    pAnimData.AnimEventSort()

    nCount = 0
    for i in range(0, pAnimData.vecAnimEvent.size()):
        if pAnimData.vecAnimEvent[i].eEventID == EVENT_ANIM_HIT and pAnimData.vecAnimEvent[i].fTime > 0.0:
            m_edDamage[nCount].EnableWindow(True)
            m_vEventAnimHit[nCount] = pAnimData.vecAnimEvent[i]
            if m_vEventAnimHit[nCount]:
                sDamage: "CString" = None
                sDamage.Format(L"%d", m_vEventAnimHit[nCount].uiDamage)
                m_edDamage[nCount].SetWindowText(sDamage)

            nCount += 1

    for i in range(nCount, MAX_HIT_EVENT_COUNT):
        m_edDamage[i].SetWindowText(L"")
        m_edDamage[i].EnableWindow(False)
        m_vEventAnimHit[i] = None

def OnMenuAnimSet(self) -> None:
    # 항목에 애니메이션 파일을 설정한다.
    USES_CONVERSION

    nIndex = m_ltAnimItem.GetSelectionMark()

    szOpenFilter = L"Animation File (*.anm)|*.anm||"
    CFileDialog fileDlg(True, None, None, OFN_HIDEREADONLY, szOpenFilter)
    if fileDlg.DoModal() == IDOK:
        sLoadFilePath = fileDlg.GetPathName()
        sLoadFileName = fileDlg.GetFileName()
        m_ltAnimItem.SetItem(nIndex, 2, LVIF_TEXT, sLoadFileName, 0, 0, 0, 0)

        # 캐릭터의 Property에 설정해 준다.
        pCharacterProp = m_pCharacter.GetProperty()
        if pCharacterProp:
            # Property에 Anim 폴더 경로를 지정한다. (상대 경로)
            #pCharacterProp->SetAnimPath(GetAnimPath(sLoadFilePath));

            # property에 애니메이션 파일 정보를 추가한다.
            sAnimID = m_ltAnimItem.GetItemText(nIndex, 0)
            uiAnimKey = _wtoi(sAnimID)
            #
            sAnimFileName = GetAnimPath(sLoadFilePath)
            sAnimFileName += W2A(sLoadFileName)

            pAnimData = m_pAnimTable.Add(uiAnimKey, sAnimFileName)

            SetAnimData(uiAnimKey)

            # Play Time을 저장한다.
            m_pCharacter.Update(0.1)
            pAnimData.fPlayTime = m_pCharacter.GetBaseDurationAnimTime()

def OnMenuAnimDelete(self) -> None:
    # 항목에 있는 애니메이션을 삭제한다.
    if not m_pCharacter:
        return

    USES_CONVERSION

    nIndex = m_ltAnimItem.GetSelectionMark()

    sAnimID = m_ltAnimItem.GetItemText(nIndex, 0)
    uiAnimKey = _wtoi(sAnimID)

    # 프로퍼티의 테이블에서 삭제한다.
    m_pAnimTable.Remove(uiAnimKey)

    # 리스트 목록에서 제거한다.
    m_ltAnimItem.SetItemText(nIndex, 2, L"")

#
# 절대경로를 입력받아 상대경로로 반환한다.
# \param sPathName anim파일의 절대 경로
# return Peoperty에 설정하기 위한 상대 경로
def GetAnimPath(self, sPathName) -> "str":
    USES_CONVERSION

    sAnimPath = "."
    sPathName = sPathName.MakeLower()

    if sPathName.Find(PATH_ANIM_HUMAN_FEMALE) >= 0:
        sAnimPath += W2A(PATH_ANIM_HUMAN_FEMALE)
    elif sPathName.Find(PATH_ANIM_HUMAN_MALE) >= 0:
        sAnimPath += W2A(PATH_ANIM_HUMAN_MALE)
    elif sPathName.Find(PATH_ANIM_MAJIN_FEMALE) >= 0:
        sAnimPath += W2A(PATH_ANIM_MAJIN_FEMALE)
    elif sPathName.Find(PATH_ANIM_MAJIN_MALE) >= 0:
        sAnimPath += W2A(PATH_ANIM_MAJIN_MALE)
    elif sPathName.Find(PATH_ANIM_NAMEK) >= 0:
        sAnimPath += W2A(PATH_ANIM_NAMEK)
    elif sPathName.Find(PATH_ANIM_MOB) >= 0:
        sAnimPath += W2A(PATH_ANIM_MOB)
    elif sPathName.Find(PATH_ANIM_NPC) >= 0:
        sAnimPath += W2A(PATH_ANIM_NPC)

    return sAnimPath

def OnBnClickedRaEnergy(self) -> None:
    # 프로퍼티에 설정한다.
    for i in range(0, MAX_HIT_EVENT_COUNT):
        if m_vEventAnimHit[i]:
            m_vEventAnimHit[i].eAttackType = ATTACK_TYPE_ENERGY

def OnBnClickedRaPhysical(self) -> None:
    # 프로퍼티에 설정한다.
    for i in range(0, MAX_HIT_EVENT_COUNT):
        if m_vEventAnimHit[i]:
            m_vEventAnimHit[i].eAttackType = ATTACK_TYPE_PHYSICAL

def ChangeDamage(self, nIndex) -> None:
    sDamage: "CString" = None

    if not m_vEventAnimHit[nIndex]:
        return

    # 총합이 100이 넘으면 에러를 출력하고 원래값으로 되돌린다.
    nTotalDamage = 0
    for i in range(0, MAX_HIT_EVENT_COUNT):
        if m_edDamage[i]:
            m_edDamage[i].GetWindowText(sDamage)
            nTotalDamage += _wtoi(sDamage)

    if nTotalDamage <= 100:
        m_edDamage[nIndex].GetWindowText(sDamage)
        m_vEventAnimHit[nIndex].uiDamage = (_wtoi(sDamage))
    else:  # 100보다 크면
        sDamage.Format(L"%d", m_vEventAnimHit[nIndex].uiDamage)
        m_edDamage[nIndex].SetWindowText(sDamage)
        MessageBox(L"Total Damage is Over then 100")

def OnSize(self, nType, cx, cy) -> None:
    CFormView.OnSize(nType, cx, cy)

    SetScrollSizes(MM_TEXT, CSize(cx, cy))

def OnEnChangeEdDamage00(self) -> None:
    ChangeDamage(0)

def OnEnChangeEdDamage01(self) -> None:
    ChangeDamage(1)

def OnEnChangeEdDamage02(self) -> None:
    ChangeDamage(2)

def OnEnChangeEdDamage03(self) -> None:
    ChangeDamage(3)

def OnEnChangeEdDamage04(self) -> None:
    ChangeDamage(4)

def OnEnChangeEdDamage05(self) -> None:
    ChangeDamage(5)

def OnEnChangeEdDamage06(self) -> None:
    ChangeDamage(6)

def OnEnChangeEdDamage07(self) -> None:
    ChangeDamage(7)

def OnEnChangeEdDamage08(self) -> None:
    ChangeDamage(8)

def OnEnChangeEdDamage09(self) -> None:
    ChangeDamage(9)

def OnEnChangeEdDamage10(self) -> None:
    ChangeDamage(10)

def OnEnChangeEdDamage11(self) -> None:
    ChangeDamage(11)

def OnEnChangeEdDamage12(self) -> None:
    ChangeDamage(12)

def OnEnChangeEdDamage13(self) -> None:
    ChangeDamage(13)

def OnEnChangeEdDamage14(self) -> None:
    ChangeDamage(14)

def OnEnChangeEdDamage15(self) -> None:
    ChangeDamage(15)

def CreateAnimFileMap(self) -> None:
    m_mapAnimFile.clear()

    #TODO: 디폴트 파일명을 위한 맵을 정의한다.
