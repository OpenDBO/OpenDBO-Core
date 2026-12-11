# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MaterialPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/MaterialPropDlg.cpp` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MaterialPropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)

from MaterialPropDlg import *  # noqa: F403 (it is fine)

# MaterialPropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CMaterialPropDlg::IDD, pParent)
        def m_pNtlWorldPropMaterialController(arg0) -> ",":
            m_pNtlWorldPropMaterialController = NTL_NEW CNtlWorldPropMaterialController


def __del__(self):
    NTL_DELETE(m_pNtlWorldPropMaterialController)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedExport):
            def ON_BN_CLICKED(arg0, OnBnClickedDelete):
                def ON_BN_CLICKED(arg0, OnBnClickedAllDelete):
                    def ON_BN_CLICKED(arg0, OnBnClickedAllUpdate):
                        def END_MESSAGE_MAP():


                            # MaterialPropDlg 메시지 처리기입니다.

                            def OnInitDialog(self) -> "BOOL":
                                CDialog.OnInitDialog()

                                m_pNtlWorldPropMaterialController.LoadScript("Tool\\Saber\\Script\\materialproperty.xml")

                                UpdateData(False)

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
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    return CDialog.WindowProc(message, wParam, lParam)

def OnBnClickedOk(self) -> None:
    WorkProc(eWORK_UPDATE)

def OnBnClickedExport(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    WorkProc(eWORK_EXPORT)
def OnBnClickedDelete(self) -> None:
    WorkProc(eWORK_DELETE)

def OnBnClickedAllDelete(self) -> None:
    WorkProc(eWORK_DELETE_ALL)

def OnBnClickedAllUpdate(self) -> None:
    WorkProc(eWORK_UPDATE_ALL)

def WorkProc(self, eWork) -> None:
    if eWork == eWORK_EXPORT:
        CFileDialog FileDlg(False, "select save file", "Material_Property", OFN_HIDEREADONLY, "Data Files (*.bmp)|*.bmp||")
        FileDlg.m_ofn.lpstrInitialDir = "Tool\\Saber\\Texture\\Grid Map\\"

        if FileDlg.DoModal() == IDOK:
            m_pNtlWorldPropMaterialController.SaveImage(FileDlg.GetPathName().GetBuffer())
            .AfxMessageBox("Done.")
            OnOK()
    elif .AfxMessageBox("Are you sure?", MB_YESNO) == IDYES:
        if eWork == eWORK_UPDATE or eWork == eWORK_DELETE:
            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
            if dGETHDL().m_pFieldUIManager.IsSingleSelected():
                CurFieldMidPosInUI = dGETHDL().m_pFieldUIManager.GetFieldMidPos()
                CurFieldMidPosInWorld = dGETHDL().m_pFieldUIManager.GetWorldPT(CurFieldMidPosInUI)

                ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(CurFieldMidPosInWorld, False)

                match eWork:
                    case eWORK_UPDATE:
                        m_pNtlWorldPropMaterialController.UpdatePropertyPosInWorld(CurFieldMidPosInWorld)
                    break
                    case eWORK_DELETE:
                        m_pNtlWorldPropMaterialController.DeletePropertyPosInWorld(CurFieldMidPosInWorld)
                    break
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

                CProgressWnd WndProgress(AfxGetMainWnd(), "material tile property.")
                iRange = (((SPos.z - dGET_WORLD_PARAM().WorldFieldSize - EPos.z) / dGET_WORLD_PARAM().WorldFieldSize) + 1)*
                (((SPos.x - dGET_WORLD_PARAM().WorldFieldSize - EPos.x) / dGET_WORLD_PARAM().WorldFieldSize) + 1)
                iCur = 0

                WndProgress.GoModal()
                WndProgress.SetRange(0, iRange)
                while True:  # was: for(RwReal i = EPos.z; i <= SPos.z - dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                    while True:  # was: for(RwReal j = EPos.x; j <= SPos.x - dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                        CurPos: "RwV3d" = None
                        cText = [None] * 64  # was RwChar[64]
                        CurPos.x = j + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)
                        CurPos.z = i + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)

                        match eWork:
                            case eWORK_UPDATE:
                                .sprintf_s(cText, 64, "%d / %d fields is now updating.", iCur += 1, iRange)
                            WndProgress.SetText(cText)
                            m_pNtlWorldPropMaterialController.UpdatePropertyPosInWorld(CurPos)
                            break
                            case eWORK_DELETE:
                                .sprintf_s(cText, 64, "%d / %d fields is now deleting.", iCur += 1, iRange)
                            WndProgress.SetText(cText)
                            m_pNtlWorldPropMaterialController.DeletePropertyPosInWorld(CurPos)
                            break

                        WndProgress.StepIt()
                        WndProgress.PeekAndPump()
                WndProgress.SetText("Done.")
        elif eWork == eWORK_UPDATE_ALL or eWork == eWORK_DELETE_ALL:
            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            iRange = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum

            CProgressWnd WndProgress(AfxGetMainWnd(), "material tile property.")
            WndProgress.GoModal()
            WndProgress.SetRange(0, iRange)
            for i in range(0, iRange + 1):
                cText = [None] * 64  # was RwChar[64]
                match eWork:
                    case eWORK_UPDATE_ALL:
                        .sprintf_s(cText, 64, "%d / %d fields is now updating.", i + 1, iRange)
                    WndProgress.SetText(cText)
                    m_pNtlWorldPropMaterialController.UpdatePropertyPosInWorld(pFields[i].GetSPos())
                    break
                    case eWORK_DELETE_ALL:
                        .sprintf_s(cText, 64, "%d / %d fields is now deleting.", i + 1, iRange)
                    WndProgress.SetText(cText)
                    m_pNtlWorldPropMaterialController.DeletePropertyPosInWorld(pFields[i].GetSPos())
                    break

                WndProgress.StepIt()
                WndProgress.PeekAndPump()
            WndProgress.SetText("Done.")
        .AfxMessageBox("Done.")
        OnOK()
