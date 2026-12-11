# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ViewControlDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/ViewControlDlg.cpp` (465 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ViewControlDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from ViewControlDlg import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)
from DirectApp import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


# CViewControlDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CViewControlDlg::IDD, pParent)
        def m_fTeleportX() -> ",":
            def m_fTeleportZ() -> ",":
                def m_fAvatarSpeed() -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_COMBO_WORLD_NAME, m_comboWorld)
    DDX_Text(pDX, IDC_EDIT_TELEPORT_X, m_fTeleportX)
    DDX_Text(pDX, IDC_EDIT_TELEPORT_Z, m_fTeleportZ)
    DDX_Text(pDX, IDC_EDIT_AVATAR_SPEED, m_fAvatarSpeed)
    DDX_Text(pDX, IDC_EDIT_WORLD_MIN_X, m_fWorldMinX)
    DDX_Text(pDX, IDC_EDIT_WORLD_MIN_Z, m_fWorldMinZ)
    DDX_Text(pDX, IDC_EDIT_WORLD_MAX_X, m_fWorldMaxX)
    DDX_Text(pDX, IDC_EDIT_WORLD_MAX_Z, m_fWorldMaxZ)

    DDV_MinMaxFloat(pDX, m_fTeleportX, -10000.0, 10000.0)
    DDV_MinMaxFloat(pDX, m_fTeleportZ, -10000.0, 10000.0)
    DDV_MinMaxFloat(pDX, m_fAvatarSpeed, 1, 100)
    DDX_Control(pDX, IDC_COMBO_AVATAR_RACE, m_comboRace)
    DDX_Control(pDX, IDC_COMBO_AVATAR_CLASS, m_comboClass)
    DDX_Control(pDX, IDC_COMBO_AVATAR_GENDER, m_comboGender)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_EN_CHANGE(arg0, OnEnChangeEditTeleportX):
        def ON_BN_CLICKED(arg0, OnBnClickedOk):
            def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeComboAvatarRace):
                def ON_BN_CLICKED(arg0, OnBnClickedCancel):
                    def END_MESSAGE_MAP():


                        # CViewControlDlg 메시지 처리기입니다.

                        def OnInitDialog(self) -> "BOOL":
                            CDialog.OnInitDialog()

                            # TODO:  여기에 추가 초기화 작업을 추가합니다.

                            # world table 등록.
                            pWorldTbl = API_GetTableContainer().GetWorldTable()

                            it: "CTable.TABLEIT" = None
                            itbegin = pWorldTbl.Begin()
                            itend = pWorldTbl.End()


                            dict mapWorld
                            dict.iterator itSearch

                            pWorldTblData = GetActiveWorldTableData()
                            if not pWorldTblData:
                                SetActiveWorldTableData( itbegin.second )
                                pWorldTblData = GetActiveWorldTableData()


                            for it in range(itbegin, itend):
                                pWorldTblData = sWORLD_TBLDAT((*it).second)

                                strName = pWorldTblData.szName
                                itSearch = mapWorld.find(strName)
                                if itSearch == mapWorld.end():
                                    nIndex = m_comboWorld.AddString(_T(pWorldTblData.szName))
                                    m_comboWorld.SetItemData(nIndex, pWorldTblData)

                                    mapWorld[strName] = 0

                            # current world name.
                            SetDlgItemText( IDC_EDIT_WORLD_NAME, _T(pWorldTblData.szName) )

                            nComboNum = m_comboWorld.GetCount()
                            for i in range(0, nComboNum):
                                if pWorldTblData == m_comboWorld.GetItemData(i):
                                    m_comboWorld.SetCurSel(i)
                                    break

                            m_fWorldMinX = pWorldTblData.vEnd.x
                            m_fWorldMinZ = pWorldTblData.vEnd.z

                            m_fWorldMaxX = pWorldTblData.vStart.x
                            m_fWorldMaxZ = pWorldTblData.vStart.z

                            if m_eType != EWORLD_CREATE:
                                pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

                                # avatar race/class/gender
                                InitRace()

                                # class
                                InitClass(GetAvatarRace(), GetAvatarClass())

                                # gender
                                InitGender(GetAvatarRace(), GetAvatarGender())

                                # teleport position

                                vPos = pSobAvatar.GetPosition()

                                m_fTeleportX = vPos.x
                                m_fTeleportZ = vPos.z

                                # avatar speed
                                m_fAvatarSpeed = Logic_GetFrontRunSpeed(pSobAvatar)

                            # control enable
                            GetDlgItem(IDC_COMBO_WORLD_NAME).EnableWindow(False)
                            GetDlgItem(IDC_COMBO_AVATAR_RACE).EnableWindow(False)
                            GetDlgItem(IDC_COMBO_AVATAR_CLASS).EnableWindow(False)
                            GetDlgItem(IDC_COMBO_AVATAR_GENDER).EnableWindow(False)
                            GetDlgItem(IDC_EDIT_TELEPORT_X).EnableWindow(False)
                            GetDlgItem(IDC_EDIT_TELEPORT_Z).EnableWindow(False)
                            GetDlgItem(IDC_EDIT_AVATAR_SPEED).EnableWindow(False)

                            if m_eType == EWORLD_CREATE:
                                GetDlgItem(IDC_COMBO_WORLD_NAME).EnableWindow(True)
                                GetDlgItem(IDC_EDIT_TELEPORT_X).EnableWindow(True)
                                GetDlgItem(IDC_EDIT_TELEPORT_Z).EnableWindow(True)
                            elif m_eType == EWORLD_CHANGE:
                                GetDlgItem(IDC_COMBO_WORLD_NAME).EnableWindow(True)
                            elif m_eType == EAVATAR_RACE:
                                GetDlgItem(IDC_COMBO_AVATAR_RACE).EnableWindow(True)
                                GetDlgItem(IDC_COMBO_AVATAR_CLASS).EnableWindow(True)
                                GetDlgItem(IDC_COMBO_AVATAR_GENDER).EnableWindow(True)
                            elif m_eType == EAVATAR_TELEPORT:
                                GetDlgItem(IDC_EDIT_TELEPORT_X).EnableWindow(True)
                                GetDlgItem(IDC_EDIT_TELEPORT_Z).EnableWindow(True)
                            else:
                                GetDlgItem(IDC_EDIT_AVATAR_SPEED).EnableWindow(True)

                            UpdateData(False)

                            return True  # return TRUE unless you set the focus to a control
                            # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnEnChangeEditTeleportX(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO:  RICHEDIT 컨트롤인 경우, 이 컨트롤은
    # CDialog::OnInitDialog() 함수를 재지정하고  마스크에 OR 연산하여 설정된
    # ENM_CHANGE 플래그를 지정하여 CRichEditCtrl().SetEventMask()를 호출해야만
    # 해당 알림 메시지를 보냅니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.

def OnBnClickedOk(self) -> None:
    UpdateData(True)

    match m_eType:
        case EWORLD_CREATE:
            nIndex = m_comboWorld.GetCurSel()
            pSelWorldTable = m_comboWorld.GetItemData(nIndex)
            pApp = CNtlApplication.GetInstance()

            SetActiveWorldTableData(pSelWorldTable)

            pApp.m_vAvatarInitPos.x = m_fTeleportX
            pApp.m_vAvatarInitPos.y = 400.
            pApp.m_vAvatarInitPos.z = m_fTeleportZ

            break
        case EWORLD_CHANGE:
            pActiveWorldTable = GetActiveWorldTableData()
            nIndex = m_comboWorld.GetCurSel()
            pSelWorldTable = m_comboWorld.GetItemData(nIndex)

            if pActiveWorldTable != pSelWorldTable:
                SetActiveWorldTableData(pSelWorldTable)

                pApp = CNtlApplication.GetInstance()
                pApp.OnWorldChange()
            break
        case EAVATAR_RACE:
            nIndex: "int" = None
            RwUInt8 byRace, byClass, byGender

            nIndex = m_comboRace.GetCurSel()
            byRace = m_comboRace.GetItemData(nIndex)

            nIndex = m_comboClass.GetCurSel()
            byClass = m_comboClass.GetItemData(nIndex)

            nIndex = m_comboGender.GetCurSel()
            byGender = m_comboGender.GetItemData(nIndex)

            SetAvatarRace(byRace)
            SetAvatarClass(byClass)
            SetAvatarGender(byGender)

            pApp = CNtlApplication.GetInstance()
            pApp.OnAvatarChange()

            pMainFrame = AfxGetMainWnd()
            pSkillPane = pMainFrame.GetSkillPane()
            if pSkillPane.GetSafeHwnd():
                pSkillPane.InitSkill()

            break
        case EAVATAR_TELEPORT:
            pActiveWorldTable = GetActiveWorldTableData()

            if m_fTeleportX <= pActiveWorldTable.vEnd.x or m_fTeleportZ <= pActiveWorldTable.vEnd.z or m_fTeleportX >= pActiveWorldTable.vStart.x or m_fTeleportZ >= pActiveWorldTable.vStart.z:
                AfxMessageBox("Not Invalid Position !!!")
            else:
                pApp = CNtlApplication.GetInstance()
                pApp.OnTeleport(m_fTeleportX, m_fTeleportZ)
            break
        case EAVATAR_SPEED:
            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            Logic_SetSpeed(pSobAvatar, m_fAvatarSpeed, m_fAvatarSpeed)
            break
        case _:
            NTL_ASSERT(False, "CViewControlDlg::OnBnClickedOk, Invalid view contolDog type")

    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnOK()

def InitRace(self) -> None:
    nIndex: "int" = None

    # race
    nIndex = m_comboRace.AddString(_T("HUMAN"))
    m_comboRace.SetItemData(nIndex, RACE_HUMAN)

    nIndex = m_comboRace.AddString(_T("NAMEK"))
    m_comboRace.SetItemData(nIndex, RACE_NAMEK)

    nIndex = m_comboRace.AddString(_T("MAJIN"))
    m_comboRace.SetItemData(nIndex, RACE_MAJIN)

    byRace = GetAvatarRace()
    if byRace == RACE_HUMAN:
        m_comboRace.SetCurSel(0)
    elif byRace == RACE_NAMEK:
        m_comboRace.SetCurSel(1)
    elif byRace == RACE_MAJIN:
        m_comboRace.SetCurSel(2)


def InitClass(self, byRace, bySelClass) -> None:
    m_comboClass.ResetContent()

    nIndex: "int" = None

    if byRace == RACE_HUMAN:
        nIndex = m_comboClass.AddString(_T("STREET_FIGHTER"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_STREET_FIGHTER)

        nIndex = m_comboClass.AddString(_T("SWORD_MASTER"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_SWORD_MASTER)

        nIndex = m_comboClass.AddString(_T("CRANE_ROSHI"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_CRANE_ROSHI)

        nIndex = m_comboClass.AddString(_T("TURTLE_ROSHI"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_TURTLE_ROSHI)

    #	nIndex = m_comboClass.AddString(_T("GUN_MANIA"));
    #	m_comboClass.SetItemData(nIndex, (DWORD_PTR)PC_CLASS_GUN_MANIA);

    #	nIndex = m_comboClass.AddString(_T("MECH_MANIA"));
    #	m_comboClass.SetItemData(nIndex, (DWORD_PTR)PC_CLASS_MECH_MANIA);

    elif byRace == RACE_NAMEK:
        nIndex = m_comboClass.AddString(_T("DARK_WARRIOR"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_DARK_WARRIOR)

        nIndex = m_comboClass.AddString(_T("SHADOW_KNIGHT"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_SHADOW_KNIGHT)

        nIndex = m_comboClass.AddString(_T("POCO_SUMMONER"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_POCO_SUMMONER)

        nIndex = m_comboClass.AddString(_T("DENDEN_HEALER"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_DENDEN_HEALER)

    elif byRace == RACE_MAJIN:
        nIndex = m_comboClass.AddString(_T("GRAND_MA"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_GRAND_MA)

        nIndex = m_comboClass.AddString(_T("ULTI_MA"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_ULTI_MA)

        nIndex = m_comboClass.AddString(_T("PLAS_MA"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_PLAS_MA)

        nIndex = m_comboClass.AddString(_T("KAR_MA"))
        m_comboClass.SetItemData(nIndex, PC_CLASS_KAR_MA)

    if bySelClass == 0xff:
        m_comboClass.SetCurSel(0)
    else:
        nNum = m_comboClass.GetCount()
        for i in range(0, nNum):
            if bySelClass == m_comboClass.GetItemData(i):
                m_comboClass.SetCurSel(i)
                break

def InitGender(self, byRace, bySelGender) -> None:
    m_comboGender.ResetContent()

    nIndex: "int" = None

    if byRace == RACE_HUMAN:
        nIndex = m_comboGender.AddString(_T("GENDER_MALE"))
        m_comboGender.SetItemData(nIndex, GENDER_MALE)

        nIndex = m_comboGender.AddString(_T("FEMALE"))
        m_comboGender.SetItemData(nIndex, GENDER_FEMALE)
    elif byRace == RACE_NAMEK:
        nIndex = m_comboGender.AddString(_T("ONE_SEX"))
        m_comboGender.SetItemData(nIndex, GENDER_ONE_SEX)
    elif byRace == RACE_MAJIN:
        nIndex = m_comboGender.AddString(_T("GENDER_MALE"))
        m_comboGender.SetItemData(nIndex, GENDER_MALE)

        nIndex = m_comboGender.AddString(_T("FEMALE"))
        m_comboGender.SetItemData(nIndex, GENDER_FEMALE)

    if bySelGender == 0xff:
        m_comboGender.SetCurSel(0)
    else:
        nNum = m_comboGender.GetCount()
        for i in range(0, nNum):
            if bySelGender == m_comboGender.GetItemData(i):
                m_comboGender.SetCurSel(i)
                break

def OnCbnSelchangeComboAvatarRace(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    nIndex = m_comboRace.GetCurSel()
    byRace = m_comboRace.GetItemData(nIndex)

    InitClass(byRace, 0xff)
    InitGender(byRace, 0xff)

def OnBnClickedCancel(self) -> None:
    if m_eType == EWORLD_CREATE:
        AfxMessageBox(_T("Oops! Don't do that!"))
        return

    OnCancel()
