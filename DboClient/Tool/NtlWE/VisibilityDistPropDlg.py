# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/VisibilityDistPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/VisibilityDistPropDlg.cpp` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# VisibilityDistPropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from VisibilityDistPropDlg import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldMergeManager import *  # noqa: F403 (it is fine)
from progresswnd import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)


# CVisibilityDistPropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CVisibilityDistPropDlg::IDD, pParent)
        def m_RangeMin(_T) -> ",":
            def m_RangeMax(_T) -> ",":
                def m_Dist(_T) -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_RANGE_MIN, m_RangeMin)
    DDX_Text(pDX, IDC_RANGE_MAX, m_RangeMax)
    DDX_Text(pDX, IDC_DIST, m_Dist)
    DDX_Control(pDX, IDC_APPLY_ALL, m_AllFields)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def END_MESSAGE_MAP():


            def PreTranslateMessage(self, pMsg) -> "BOOL":
                if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                    UpdateData(True)
                    UpdateData(False)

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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnBnClickedOk(self) -> None:
    UpdateData(True)

    IsAField = dGETHDL().m_pFieldUIManager.IsSingleSelected()
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
    pFields = CNtlWorldField(pFieldMgr.GetFields())
    Min = RwReal(atof(m_RangeMin.GetBuffer(0)))
    Max = RwReal(atof(m_RangeMax.GetBuffer(0)))
    Dist = RwReal(atof(m_Dist.GetBuffer(0)))
    All = RwBool(m_AllFields.GetCheck())
    CProgressWnd WndProgress(AfxGetMainWnd(), "Visibility Distance")
    StrProgress = [None] * 128  # was RwChar[128]
    NumFields: "RwInt32" = None

    WndProgress.GoModal()

    if not m_AllFields.GetCheck():
        if IsAField:
            CurFieldMidPosInUI = dGETHDL().m_pFieldUIManager.GetFieldMidPos()
            CurFieldMidPosInWorld = dGETHDL().m_pFieldUIManager.GetWorldPT(CurFieldMidPosInUI)
            ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(CurFieldMidPosInWorld, False)

            WndProgress.SetRange(0, 1)
            .sprintf_s(StrProgress, 128, "%d's Field is now progressing.", pFieldMgr.GetFieldIdx(CurFieldMidPosInWorld))
            WndProgress.SetText(StrProgress)
            WndProgress.StepIt()
            WndProgress.PeekAndPump()

            CNtlWorldMergeManager.GetInstance().OnObjVisibilityDistChange(pFieldMgr.GetFieldIdx(CurFieldMidPosInWorld), Dist, Min, Max)
        else:
            RTInUI = dGETHDL().m_pFieldUIManager.GetFieldDragInfo()
            RwV3d STmp, ETmp
            STmp.x = RwReal(RTInUI.left)
            STmp.z = RwReal(RTInUI.top)
            ETmp.x = RwReal(RTInUI.right)
            ETmp.z = RwReal(RTInUI.bottom)
            SPos = dGETHDL().m_pFieldUIManager.GetWorldPT(STmp)
            EPos = dGETHDL().m_pFieldUIManager.GetWorldPT(ETmp)
            ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(SPos, False)
            ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(EPos, False)

            NumFields = 0
            while True:  # was: for(RwReal i = EPos.z; i <= SPos.z - dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                while True:  # was: for(RwReal j = EPos.x; j <= SPos.x - dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                    NumFields += 1

            WndProgress.SetRange(0, NumFields)

            while True:  # was: for(RwReal i = EPos.z; i <= SPos.z - dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                while True:  # was: for(RwReal j = EPos.x; j <= SPos.x - dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                    CurPos: "RwV3d" = None
                    CurPos.x = j + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)
                    CurPos.z = i + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)

                    .sprintf_s(StrProgress, 128, "%d's Field is now progressing.", pFieldMgr.GetFieldIdx(CurPos))
                    WndProgress.SetText(StrProgress)
                    WndProgress.StepIt()
                    WndProgress.PeekAndPump()

                    CNtlWorldMergeManager.GetInstance().OnObjVisibilityDistChange(pFieldMgr.GetFieldIdx(CurPos), Dist, Min, Max)
    else:
        NumAllFields = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum

        WndProgress.SetRange(0, NumAllFields)

        for i in range(0, NumAllFields):
            .sprintf_s(StrProgress, 128, "%d's Field is now progressing.", pFieldMgr.GetFieldIdx(pFields[i].GetSPos()))
            WndProgress.SetText(StrProgress)
            WndProgress.StepIt()
            WndProgress.PeekAndPump()

            CNtlWorldMergeManager.GetInstance().OnObjVisibilityDistChange(pFieldMgr.GetFieldIdx(pFields[i].GetSPos()), Dist, Min, Max)

    WndProgress.SetText("Done.")
    Sleep(100)

    OnOK()
