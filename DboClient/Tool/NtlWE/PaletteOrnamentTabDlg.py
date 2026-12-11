# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteOrnamentTabDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteOrnamentTabDlg.cpp` (272 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteOrnamentTabDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteOrnamentTabDlg import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from PaletteOrnament import *  # noqa: F403 (it is fine)
from PaletteDecalDlg import *  # noqa: F403 (it is fine)
from PaletteDecalVolumeDlg import *  # noqa: F403 (it is fine)
from PalettePlantDlg import *  # noqa: F403 (it is fine)
from PaletteHeatHazeDlg import *  # noqa: F403 (it is fine)
from PaletteDojoDlg import *  # noqa: F403 (it is fine)

# CPaletteOrnamentTabDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteOrnamentTabDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_WATER_TAB, m_TabCtrl)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnTcnSelchangeWaterTab):
        def ON_NOTIFY(arg0, arg1, OnTcnSelchangingWaterTab):
            def END_MESSAGE_MAP():


                # CPaletteOrnamentTabDlg 메시지 처리기입니다.

                def InitializeWorldData(self) -> "VOID":
                    m_TabCtrl.DeleteAllItems()

                    for i in range(0, ETAB_ID_NUM):
                        m_eTabID[i] = ETAB_ID_NONE

                    iIdx = 0
                    item: "TCITEM" = None
                    item.mask = TCIF_TEXT

                    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                        item.pszText = "Ornament"
                        m_TabCtrl.InsertItem(iIdx, item)
                        m_eTabID[iIdx] = ETAB_ID_ORNAMENT
                        iIdx += 1

                    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                        item.pszText = "Decal"
                        m_TabCtrl.InsertItem(iIdx, item)
                        m_eTabID[iIdx] = ETAB_ID_DECAL
                        iIdx += 1

                    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                        item.pszText = "Volume Decal"
                        m_TabCtrl.InsertItem(iIdx, item)
                        m_eTabID[iIdx] = ETAB_ID_DECAL_VOLUME
                        iIdx += 1

                    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                        item.pszText = "Plant"
                        m_TabCtrl.InsertItem(iIdx, item)
                        m_eTabID[iIdx] = ETAB_ID_PLANT
                        iIdx += 1

                    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                        item.pszText = "heatHaze"
                        m_TabCtrl.InsertItem(iIdx, item)
                        m_eTabID[iIdx] = ETAB_ID_HEATHAZE
                        iIdx += 1

                    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                        item.pszText = "Dojo"
                        m_TabCtrl.InsertItem(iIdx, item)
                        m_eTabID[iIdx] = ETAB_ID_DOJO
                        iIdx += 1

                    m_TabCtrl.SetCurSel(0)

def OnTcnSelchangeWaterTab(self, pNMHDR, pResult) -> None:
    pFrm = dGETFRM()
    CurSel = m_TabCtrl.GetCurSel()

    if CurSel < 0:
        return

    match m_eTabID[CurSel]:
        case ETAB_ID_ORNAMENT:
            pFrm.m_pOrnamentPalette.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_ORNAMENT

            break
        case ETAB_ID_DECAL:
            pFrm.m_pDecalPalette.ShowWindow(SW_SHOW)
            pFrm.m_pDecalPalette.InitializeWorldData()
            dGET_CUR_PALETTE() = ePM_DECAL

            break
        case ETAB_ID_DECAL_VOLUME:
            pFrm.m_pDecalVolumePalette.ShowWindow(SW_SHOW)
            pFrm.m_pDecalVolumePalette.InitializeWorldData()
            dGET_CUR_PALETTE() = ePM_DECAL_VOLUME

            break
        case ETAB_ID_PLANT:
            pFrm.m_pPlantPalette.ShowWindow(SW_SHOW)
            pFrm.m_pPlantPalette.InitializeWorldData()
            dGET_CUR_PALETTE() = ePM_PLANT

            break
        case ETAB_ID_HEATHAZE:
            pFrm.m_pHeatHazePalette.ShowWindow(SW_SHOW)
            pFrm.m_pHeatHazePalette.InitializeWorldData()
            dGET_CUR_PALETTE() = ePM_HEATHAZE

            break
        case ETAB_ID_DOJO:
            pFrm.m_pDojoPalette.ShowWindow(SW_SHOW)
            pFrm.m_pDojoPalette.InitializeWorldData()
            dGET_CUR_PALETTE() = ePM_DOJO

            break

    *pResult = 0

def OnTcnSelchangingWaterTab(self, pNMHDR, pResult) -> None:
    pFrm = dGETFRM()
    CurSel = m_TabCtrl.GetCurSel()

    if CurSel < 0:
        return

    match m_eTabID[CurSel]:
        case ETAB_ID_ORNAMENT:
            pFrm.m_pOrnamentPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_DECAL:
            pFrm.m_pDecalPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_DECAL_VOLUME:
            pFrm.m_pDecalVolumePalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_PLANT:
            pFrm.m_pPlantPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_HEATHAZE:
            pFrm.m_pHeatHazePalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_DOJO:
            pFrm.m_pDojoPalette.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break

    *pResult = 0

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

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)
