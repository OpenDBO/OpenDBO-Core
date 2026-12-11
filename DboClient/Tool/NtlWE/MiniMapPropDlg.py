# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MiniMapPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/MiniMapPropDlg.cpp` (414 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MiniMapPropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)

from NtlWorldInterface import *  # noqa: F403 (it is fine)

from NtlWeControlUi import *  # noqa: F403 (it is fine)
from NtlWeAvatarController import *  # noqa: F403 (it is fine)

from MiniMapManager import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from WorldViewDlg import *  # noqa: F403 (it is fine)

from CameraAttrDlg import *  # noqa: F403 (it is fine)
from MiniMapPropDlg import *  # noqa: F403 (it is fine)

# CMiniMapPropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CMiniMapPropDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CREATE_ALL, m_CreateAll)
    DDX_Control(pDX, IDC_TEXSIZE, m_TexSizeCombo)
    DDX_Control(pDX, IDC_MINIMAP_INFO, m_MMPropCombo)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeTexsize):
        def ON_BN_CLICKED(arg0, OnBnClickedCreateAll):
            def ON_BN_CLICKED(arg0, OnBnClickedOk):
                def END_MESSAGE_MAP():


                    # CMiniMapPropDlg 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        CMiniMapManager.GetInstance().GetTexSize() = 512
                        m_TexSizeCombo.SetCurSel(4)
                        m_CreateAll.SetCheck(False)
                        m_MMPropCombo.EnableWindow(False)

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

def OnCbnSelchangeTexsize(self) -> None:
    CMiniMapManager.GetInstance().GetTexSize() = 32 << m_TexSizeCombo.GetCurSel()

    # meter per pixel
    if CMiniMapManager.GetInstance().GetTexSize() == 256:
        m_MMPropCombo.SetCurSel(0)
        m_MMPropCombo.EnableWindow(True)
    else:
        m_MMPropCombo.SetCurSel(-1)
        m_MMPropCombo.EnableWindow(False)

def OnBnClickedCreateAll(self) -> None:
    CMiniMapManager.GetInstance().GetAllFields() = RwBool(m_CreateAll.GetCheck())

def OnBnClickedOk(self) -> None:
    # Minimap Pass Object List Refresh
    acBkPath = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    GetCurrentDirectory(NTL_MAX_DIR_PATH, acBkPath)
    SetCurrentDirectory(dGET_WORLD_PARAM().CurWorkingFolderName)

    acTemp = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    sprintf_s(acTemp, NTL_MAX_DIR_PATH, "tool\\saber\\script\\minimappass.txt")
    CNtlPLGlobal.LoadMinimapPassObjectList(acTemp)

    SetCurrentDirectory(acBkPath)

    # Minimap
    IsAField = dGETHDL().m_pFieldUIManager.IsSingleSelected()
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
    pFields = CNtlWorldField(pFieldMgr.GetFields())
    OldPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    CProgressWnd WndProgress(AfxGetMainWnd(), "Create MiniMap")
    StrProgress = [None] * 128  # was RwChar[128]

    CNtlPLGlobal.m_IsMinimapRendering = True

    CMiniMapManager.GetInstance().SetMMProp(None)
    match m_MMPropCombo.GetCurSel():
        case 1:
            CMiniMapManager.GetInstance().SetMMProp(dMM_PROP_MOB)
        break
        case 2:
            CMiniMapManager.GetInstance().SetMMProp((dMM_PROP_NPC | dMM_PROP_TRIGGER))
        break
        case 3:
            CMiniMapManager.GetInstance().SetMMProp(dMM_PROP_TRIGGER)
        break

    # setup progress window
    WndProgress.GoModal()

    # backup old param
    iOldCamMode = dGETFRM().m_pCameraPortal.GetCurCamMode()
    vOldFieldView = *RwCameraGetViewWindow(CNtlPLGlobal.m_RwCamera)
    bOldFog = dGETAPP().IsWorking(eAO_FOG)
    bOldPlantSet = CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PLNAT)
    bOldVisibleDist = CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST)
    bOldFogActivation = CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_FOG_ACTIVATION)
    bOldFieldGuide = dGETAPP().IsWorking(eAO_FIELD_GUIDE_LINE)
    bOldPVSMode = CNtlPLGlobal.m_UseTerrainPVSMode


    # camera
    if iOldCamMode != 2:
        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetInstance().GetNtlTopCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(2)

    if bOldPVSMode:
        GetSceneManager().SetWorldPVSActivation(False)

    # fog
    if bOldFog:
        dGETAPP().Switch(eAO_FOG)
    # field guide line
    if bOldFieldGuide:
        dGETAPP().Switch(eAO_FIELD_GUIDE_LINE)
    # plant set
    if bOldPlantSet:
        CNtlWorldObjVisionAnalyzer.GetInstance().SetCheck(eNWOVA_PLNAT, False)
    # visible dist
    if bOldVisibleDist:
        CNtlWorldObjVisionAnalyzer.GetInstance().SetCheck(eNWOVA_VISIBILTITY_DIST, False)
    # fog cull
    if bOldFogActivation:
        CNtlWorldObjVisionAnalyzer.GetInstance().SetCheck(eNWOVA_FOG_ACTIVATION, False)

    # set minimap view window
    vFieldView: "RwV2d" = None
    vFieldView.x = RwReal(dGET_WORLD_PARAM().WorldSectorSize)
    vFieldView.y = RwReal(dGET_WORLD_PARAM().WorldSectorSize)
    RwCameraSetViewWindow(CNtlPLGlobal.m_RwCamera, vFieldView)

    # create minimap
    if not m_CreateAll.GetCheck():
        if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
            if IsAField:
                CurFieldMidPosInUI = dGETHDL().m_pFieldUIManager.GetFieldMidPos()
                CurFieldMidPosInWorld = dGETHDL().m_pFieldUIManager.GetWorldPT(CurFieldMidPosInUI)
                ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(CurFieldMidPosInWorld, False)

                WndProgress.SetRange(0, 1)
                .sprintf_s(StrProgress, 128, "%d's Field is now progressing.", pFieldMgr.GetFieldIdx(CurFieldMidPosInWorld))
                WndProgress.SetText(StrProgress)
                WndProgress.StepIt()
                WndProgress.PeekAndPump()

                CMiniMapManager.GetInstance().Create(pFieldMgr.GetFieldIdx(CurFieldMidPosInWorld))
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

                        CMiniMapManager.GetInstance().Create(pFieldMgr.GetFieldIdx(CurPos))
        elif GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            if dGETFRM().m_pWorldViewDlg.GetBlockMode() == EBLOCK_MODE_FIELD and not dGETFRM().m_pWorldViewDlg.IsSelectEmpty():
                RwV3d vSup, vInf
                dGETFRM().m_pWorldViewDlg.GetSelectBlockPos(vSup, vInf)

                RwInt32 iXNum, iYNum
                dGETFRM().m_pWorldViewDlg.GetSelectBlockNum(iXNum, iYNum)

                WndProgress.SetRange(0, iXNum * iYNum)

                vInf.x += RwReal(dGET_WORLD_PARAM().WorldFieldSize / 2)
                vInf.z += RwReal(dGET_WORLD_PARAM().WorldFieldSize / 2)
                vSup.x -= RwReal(dGET_WORLD_PARAM().WorldFieldSize / 2)
                vSup.z -= RwReal(dGET_WORLD_PARAM().WorldFieldSize / 2)

                while True:  # was: for(RwReal z = vInf.z; z <= vSup.z; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldFieldSize))  TODO(snake): figure out what this loop does
                    while True:  # was: for(RwReal x = vInf.x; x <= vSup.x; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldFieldSize))  TODO(snake): figure out what this loop does
                        CurPos: "RwV3d" = None
                        CurPos.x = x
                        CurPos.z = z

                        .sprintf_s(StrProgress, 128, "%d's Field is now progressing.", pFieldMgr.GetFieldIdx(CurPos))
                        WndProgress.SetText(StrProgress)
                        WndProgress.StepIt()
                        WndProgress.PeekAndPump()

                        CMiniMapManager.GetInstance().Create(pFieldMgr.GetFieldIdx(CurPos))

    else:
        NumAllFields = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum

        WndProgress.SetRange(0, NumAllFields)

        for i in range(0, NumAllFields):
            .sprintf_s(StrProgress, 128, "%d's Field is now progressing.", pFieldMgr.GetFieldIdx(pFields[i].GetSPos()))
            WndProgress.SetText(StrProgress)
            WndProgress.StepIt()
            WndProgress.PeekAndPump()

            CMiniMapManager.GetInstance().Create(pFieldMgr.GetFieldIdx(pFields[i].GetSPos()))

    # backup old view
    RwCameraSetViewWindow(CNtlPLGlobal.m_RwCamera, vOldFieldView)

    # camera
    if iOldCamMode != 2:
        match iOldCamMode:
            case 0:
                CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetInstance().GetNtlGameCamera())
                dGETFRM().m_pCameraPortal.SetCurCamMode(0)
                break
            case 1:
                pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
                pMatrix = RwFrameGetMatrix(pFrame)

                if GetSceneManager().GetAvailablePos(pMatrix.pos):
                    CNtlWeControlUi.GetInstance().SetActiveWeController(CNtlWeAvatarController.GetInstance())
                    dGETFRM().m_pCameraPortal.SetCurCamMode(1)
                break
    # fog
    if bOldFog:
        dGETAPP().Switch(eAO_FOG)
    # field guide line
    if bOldFieldGuide:
        dGETAPP().Switch(eAO_FIELD_GUIDE_LINE)
    # plant set
    if bOldPlantSet:
        CNtlWorldObjVisionAnalyzer.GetInstance().SetCheck(eNWOVA_PLNAT, True)
    # visible dist
    if bOldVisibleDist:
        CNtlWorldObjVisionAnalyzer.GetInstance().SetCheck(eNWOVA_VISIBILTITY_DIST, True)
    # fog cull
    if bOldFogActivation:
        CNtlWorldObjVisionAnalyzer.GetInstance().SetCheck(eNWOVA_FOG_ACTIVATION, True)

    if bOldPVSMode:
        GetSceneManager().SetWorldPVSActivation(True)

    # portal 2 OldPos
    ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(OldPos)
    CNtlWeControlUi.GetInstance().Update()

    WndProgress.SetText("Done.")
    Sleep(100)

    OnOK()

    CNtlPLGlobal.m_IsMinimapRendering = False
