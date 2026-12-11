# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformanceSectorCull.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformanceSectorCull.cpp` (211 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PalettePerformanceSectorCull.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PalettePerformanceSectorCull import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from ISectorMethodContainer import *  # noqa: F403 (it is fine)
from SectorMethodImp import *  # noqa: F403 (it is fine)
from FieldMethodImp import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)


def IMPLEMENT_DYNAMIC(arg0, arg1):


    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPalettePerformanceSectorCull::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SECTORCULL, m_SectorCull)
    DDX_Control(pDX, IDC_SSM, m_SSMCombo)
    DDX_Control(pDX, IDC_FIELD_CHECK, m_SSMFieldCheck)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedSectorcull):
        def ON_BN_CLICKED(arg0, OnBnClickedAnalyze):
            def END_MESSAGE_MAP():


                # CPalettePerformanceSectorCull 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    m_SSMCombo.ResetContent()
                    m_SSMCombo.AddString("TEX_BLEND_DENSITY < 1%")
                    m_SSMCombo.AddString("TEX_BLEND_DENSITY > 99%")
                    m_SSMCombo.AddString("GET_RULEOUT_DOODAD(UPPER,LOWER)")
                    m_SSMCombo.AddString("GET_RULEOUT_WATER(ALPHA,LOWER)")
                    m_SSMCombo.AddString("GET_TILE_TRANSPARENCY")
                    m_SSMCombo.SetCurSel(0)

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

def InitializeWorldData(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnBnClickedSectorcull(self) -> None:
    if m_SectorCull.GetCheck():
        dGETHDL().OnSectorCullProc(0)
    else:
        dGETHDL().OnSectorCullProc(1)

def Refresh(self) -> "VOID":
    pMgr = dGETMGR()

    m_SectorCull.SetCheck(False)

    if dGETHDL().m_vecSelectedSectorCullObj.size() == 1:
        pNtlPLObj = CNtlPLObject(dGETHDL().m_vecSelectedSectorCullObj[0])
        Pos = pNtlPLObj.GetPosition()
        SectorIdx = pMgr.GetSectorIdx(Pos)

        if SectorIdx == -1:
            DBO_TRACE(False, "CPalettePerformanceSectorCull::Refresh, invalid sector index.")
            return

        if pMgr.m_pSectors[SectorIdx].m_IsCulled:
            m_SectorCull.SetCheck(True)

    UpdateData(False)

def OnBnClickedAnalyze(self) -> None:
    _pSMC: "ISectorMethodContainer" = None
    _pMgr = dGETMGR()
    _pField = CNtlWorldField(_pMgr.GetFields())
    SSFlag = 0
    _CurFileMem: "CFileMem" = None

    # set a style
    if m_SSMCombo.GetCheck(0):
        SSFlag |= dSSM_FLAG_SPLAT_TEX_MIN_BLEND

    if m_SSMCombo.GetCheck(1):
        SSFlag |= dSSM_FLAG_SPLAT_TEX_MAX_BLEND

    if m_SSMCombo.GetCheck(2):
        SSFlag |= dSSM_FLAG_GET_RULE_OUT_DOODAD

    if m_SSMCombo.GetCheck(3):
        SSFlag |= dSSM_FLAG_GET_RULE_OUT_WATER

    if m_SSMCombo.GetCheck(4):
        SSFlag |= dSSM_FLAG_GET_TILE_TRANSPARENCY

    # create a method container
    if m_SSMFieldCheck.GetCheck():
        _pSMC = NTL_NEW CFieldMethodImp(SSFlag)
    else:
        _pSMC = NTL_NEW CSectorMethodImp(SSFlag)

    CProgressWnd WndProgress(AfxGetMainWnd(), "sector method generator")
    WndProgress.GoModal()
    WndProgress.SetRange(0, 5)

    WndProgress.SetText("sector method working : Analyze")
    WndProgress.StepIt()
    WndProgress.PeekAndPump()
    _pSMC.Analyze()

    WndProgress.SetText("sector method working : Execute")
    WndProgress.StepIt()
    WndProgress.PeekAndPump()
    _pSMC.Execute()


    WndProgress.SetText("sector method working : Report")
    WndProgress.StepIt()
    WndProgress.PeekAndPump()
    _pSMC.Report()

    WndProgress.StepIt()
    WndProgress.PeekAndPump()
    WndProgress.SetText("sector method working : Refresh")
    for i in range(0, 49):
        _pMgr.RefreshField(_pMgr.m_Fields7x7[1][i])

    WndProgress.StepIt()
    WndProgress.PeekAndPump()
    WndProgress.SetText("sector method working : Done")

    NTL_DELETE(_pSMC)

    .MessageBox(None, "Done", "SAVER", MB_OK | MB_TOPMOST)
