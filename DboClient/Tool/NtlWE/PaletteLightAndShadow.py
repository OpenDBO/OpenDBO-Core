# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteLightAndShadow.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteLightAndShadow.cpp` (292 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteLightAndShadow.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from PaletteLightAndShadow import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlPLSoftSpot import *  # noqa: F403 (it is fine)
from PaletteShadow import *  # noqa: F403 (it is fine)
from PaletteSoftSpot import *  # noqa: F403 (it is fine)
from PaletteWorldLight import *  # noqa: F403 (it is fine)
from PaletteLightObject import *  # noqa: F403 (it is fine)
from PaletteLightMode import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

# CPaletteLightAndShadow 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteLightAndShadow::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SAL_TAB, m_TabCtrl)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnTcnSelchangeSalTab):
        def ON_NOTIFY(arg0, arg1, OnTcnSelchangingSalTab):
            def END_MESSAGE_MAP():


                # CPaletteLightAndShadow 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    return True  # return TRUE unless you set the focus to a control
                    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # prevent keys; escape, return
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)
def OnTcnSelchangeSalTab(self, pNMHDR, pResult) -> None:
    pFrm = dGETFRM()
    CurSel = m_TabCtrl.GetCurSel()
    if CurSel < 0:
        return

    match m_eTabID[CurSel]:
        case ETAB_ID_SHADOW:
            pFrm.m_pShadowPalette.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_SHADOW

            # update display brush entity
            if dGET_BRUSH_ENTITY():
                GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
                dGET_BRUSH_ENTITY() = None

            break
        # CZ-SS
        # 	case ETAB_ID_SOFT_SPOT:
        # 		{
        # 			pFrm->m_pSoftSpotPalette->ShowWindow(SW_SHOW);
        # 			dGET_CUR_PALETTE() = ePM_SOFTSPOT;
        # 			break;
        # 		}
        case ETAB_ID_WORLD_LIGHT:
            ((AfxGetApp())).m_NtlWEApplication.m_pEventHandler.SetWLVision(True)

            pFrm.m_pWorldLightPalette.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_WORLDLIGHT
            pFrm.m_pWorldLightPalette.UpdatePropertyData(None)

            break
        case ETAB_ID_LIGHT:
            pFrm.m_pLightObjectPalette.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_LIGHTOBJECT
            pFrm.m_pLightObjectPalette.UpdatePropertyData(None)
            break
        case ETAB_ID_LIGHT_MODE:
            pFrm.m_pLightModePalette.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_LIGHTMODE
            pFrm.m_pLightModePalette.InitializeWorldData()
            pFrm.m_pLightObjectPalette.UpdatePropertyData(None)
            break

    *pResult = 0

def OnTcnSelchangingSalTab(self, pNMHDR, pResult) -> None:
    pFrm = dGETFRM()
    CurSel = m_TabCtrl.GetCurSel()
    if CurSel < 0:
        return

    match m_eTabID[CurSel]:
        case ETAB_ID_SHADOW:
            pFrm.m_pShadowPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        # CZ-SS
        # 	case ETAB_ID_SOFT_SPOT:
        # 		{
        # 			pFrm->m_pSoftSpotPalette->ShowWindow(SW_HIDE);
        # 			dGETHDL()->DeleteAllPaletteDummies();
        # 			break;
        # 		}
        case ETAB_ID_WORLD_LIGHT:
            pFrm.m_pWorldLightPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_LIGHT:
            pFrm.m_pLightObjectPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_LIGHT_MODE:
            pFrm.m_pLightModePalette.ShowWindow(SW_HIDE)
            GetSceneManager().GetWorld().GetWorldFieldMgr().SetAnotherField()
            dGETHDL().DeleteAllPaletteDummies()
            break

    *pResult = 0

def InitializeWorldData(self) -> None:
    m_TabCtrl.DeleteAllItems()

    for i in range(0, ETAB_ID_NUM):
        m_eTabID[i] = ETAB_ID_NONE

    iIdx = 0
    item: "TCITEM" = None
    item.mask = TCIF_TEXT

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        item.pszText = "Shadow"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_SHADOW
        iIdx += 1

    # CZ-SS
    # 	if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
    # 	{
    # 		item.pszText = "Soft Spot";
    # 		m_TabCtrl.InsertItem(iIdx, &item);
    # 		m_eTabID[iIdx] = ETAB_ID_SOFT_SPOT;
    # 		++iIdx;
    # 	}

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        item.pszText = "World Light"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_WORLD_LIGHT
        iIdx += 1

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        item.pszText = "Light"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_LIGHT
        iIdx += 1

    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        item.pszText = "Light Static"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_LIGHT_MODE
        iIdx += 1

    m_TabCtrl.SetCurSel(0)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def CreateWorldLightByLightObject(self, pPLEntity) -> None:
    iCurTab = -1
    for i in range(0, ETAB_ID_NUM):
        if m_eTabID[i] == ETAB_ID_WORLD_LIGHT:
            iCurTab = i

    if iCurTab == -1:
        return

    m_TabCtrl.SetCurSel(iCurTab)

    pFrm = dGETFRM()
    pFrm.m_pLightObjectPalette.ShowWindow(SW_HIDE)
    dGETHDL().DeleteAllPaletteDummies()
    pFrm.m_pLightObjectPalette.ShowWindow(SW_HIDE)

    ((AfxGetApp())).m_NtlWEApplication.m_pEventHandler.SetWLVision(True)
    pFrm.m_pWorldLightPalette.ShowWindow(SW_SHOW)
    dGET_CUR_PALETTE() = ePM_WORLDLIGHT



    pFrm.m_pWorldLightPalette.CreateWorldLightByLightObject(pPLEntity)
