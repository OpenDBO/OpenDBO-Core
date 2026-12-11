# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformance.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformance.cpp` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PalettePerformance.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from PalettePerformance import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from PalettePerformanceSectorCull import *  # noqa: F403 (it is fine)
from PalettePerformanceOcclusion import *  # noqa: F403 (it is fine)
from PalettePerformancePVS import *  # noqa: F403 (it is fine)
from PalettePerformanceImposter import *  # noqa: F403 (it is fine)


# CPalettePerformance 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPalettePerformance::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_PERFORMACE_TAB, m_TabCtrl)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnTcnSelchangePerformaceTab):
        def ON_NOTIFY(arg0, arg1, OnTcnSelchangingPerformaceTab):
            def END_MESSAGE_MAP():


                # CPalettePerformance 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    m_TabCtrl.SetCurSel(0)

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

def InitializeWorldData(self) -> None:
    m_TabCtrl.DeleteAllItems()

    for i in range(0, ETAB_ID_NUM):
        m_eTabID[i] = ETAB_ID_NONE

    iIdx = 0
    item: "TCITEM" = None
    item.mask = TCIF_TEXT

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        item.pszText = "Sector Cull"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_SECTOR_CULL
        iIdx += 1

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD or GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        item.pszText = "Occlusion"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_OCCLUSION
        iIdx += 1

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        item.pszText = "PVS"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_PVS
        iIdx += 1

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        item.pszText = "Imposter"
        m_TabCtrl.InsertItem(iIdx, item)
        m_eTabID[iIdx] = ETAB_ID_IMPOSTER
        iIdx += 1

    m_TabCtrl.SetCurSel(0)

def OnTcnSelchangePerformaceTab(self, pNMHDR, pResult) -> None:
    pFrm = dGETFRM()
    CurSel = m_TabCtrl.GetCurSel()

    if CurSel < 0:
        return

    match m_eTabID[CurSel]:
        case ETAB_ID_SECTOR_CULL:
            pFrm.m_pPerformanceSectorCull.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_PERFORMANCE_SECTORCULL
            break
        case ETAB_ID_OCCLUSION:
            pFrm.m_pPerformanceOcclusion.ShowWindow(SW_SHOW)
            pFrm.m_pPerformanceOcclusion.InitializeWorldData()
            dGET_CUR_PALETTE() = ePM_PERFORMANCE_OCCLUSION
            break
        case ETAB_ID_PVS:
            pFrm.m_pPerformancePVS.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_PERFORMANCE_PVS
            break
        case ETAB_ID_IMPOSTER:
            pFrm.m_pPerformanceImposter.ShowWindow(SW_SHOW)
            dGET_CUR_PALETTE() = ePM_PERFORMANCE_IMPOSTER
            break

    *pResult = 0

def OnTcnSelchangingPerformaceTab(self, pNMHDR, pResult) -> None:
    pFrm = dGETFRM()
    CurSel = m_TabCtrl.GetCurSel()

    if CurSel < 0:
        return

    match m_eTabID[CurSel]:
        case ETAB_ID_SECTOR_CULL:
            pFrm.m_pPerformanceSectorCull.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_OCCLUSION:
            pFrm.m_pPerformanceOcclusion.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_PVS:
            pFrm.m_pPerformancePVS.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break
        case ETAB_ID_IMPOSTER:
            pFrm.m_pPerformanceImposter.ShowWindow(SW_HIDE)
            dGETHDL().DeleteAllPaletteDummies()
            break

    *pResult = 0
