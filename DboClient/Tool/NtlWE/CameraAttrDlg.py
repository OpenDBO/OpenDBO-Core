# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/CameraAttrDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/CameraAttrDlg.cpp` (314 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CameraAttrDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from CameraAttrDlg import *  # noqa: F403 (it is fine)
from NtlGameCamera import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)
from NtlWEApplication import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)

# CCameraAttrDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CCameraAttrDlg::IDD, pParent)
        def m_strPortalX(_T) -> ",":
            def m_strPortalY(_T) -> ",":
                def m_strPortalZ(_T) -> ",":
                    def m_CamVelocity(_T) -> ",":
                        def m_FOV(_T) -> ",":
                            def m_DistFromAvatar(_T) -> ",":
                                def m_strPortalSector(_T) -> ",":
                                    def m_strPortalField(_T) -> ",":
                                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_PORTALX, m_strPortalX)
    DDX_Text(pDX, IDC_PORTALY, m_strPortalY)
    DDX_Text(pDX, IDC_PORTALZ, m_strPortalZ)
    DDX_Control(pDX, IDC_PORTALX, m_editPortalX)
    DDX_Control(pDX, IDC_PORTALY, m_editPortalY)
    DDX_Control(pDX, IDC_PORTALZ, m_editPortalZ)
    DDX_Text(pDX, IDC_CAM_VELOCITY, m_CamVelocity)
    DDX_Control(pDX, IDC_CAMERATYPE_COMBO, m_CamTypeCombo)
    DDX_Text(pDX, IDC_CAM_FOV, m_FOV)
    DDX_Text(pDX, IDC_CAM_DIST, m_DistFromAvatar)
    DDX_Text(pDX, IDC_PORTAL_SECTOR, m_strPortalSector)
    DDX_Text(pDX, IDC_PORTAL_FIELD, m_strPortalField)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, arg1):
        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCameratypeCombo):
            def ON_BN_CLICKED(arg0, OnBnClickedSectorTranslationGo):
                def ON_BN_CLICKED(arg0, OnBnClickedFieldTranslationGo):
                    def END_MESSAGE_MAP():


                        # CCameraAttrDlg 메시지 처리기입니다.

                        def SetCurCamMode(self, IdxCamMode) -> "VOID":
                            m_CamTypeCombo.SetCurSel(IdxCamMode)

                            if IdxCamMode == 2:
                                RwCameraSetProjection(CNtlPLGlobal.m_RwCamera, rwPARALLEL)

                                rt: "CRect" = None
                                ((AfxGetApp())).m_pFrm.GetClientRect(rt)

                                Width = RwReal(rt.Width())
                                Height = RwReal(rt.Height())
                                LenWidth = (dGET_WORLD_PARAM().WorldFieldSize * Width) / Height
                                FieldView: "RwV2d" = None

                                FieldView.x = LenWidth
                                FieldView.y = RwReal(dGET_WORLD_PARAM().WorldFieldSize)
                                FieldView.x /= 2.0
                                FieldView.y /= 2.0
                                RwCameraSetViewWindow(CNtlPLGlobal.m_RwCamera, FieldView)
                                #RwCameraSetFarClipPlane(CNtlPLGlobal::m_RwCamera, 2048.0f);
                                GetNtlPLOptionManager().GetInstance().SetTerrainFar(2048.0)
                            else:
                                RwCameraSetProjection(CNtlPLGlobal.m_RwCamera, rwPERSPECTIVE)
                                #RwCameraSetFarClipPlane(CNtlPLGlobal::m_RwCamera, 512.0f);
                                GetNtlPLOptionManager().GetInstance().SetTerrainFar(512.0)
                                CNtlWeControlUi.GetInstance().SetFov(RwReal(.atof(m_FOV.GetBuffer(0))))

                            UpdateData(False)
                            UpdateData(True)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    UpdateData()

    m_strPortalX = CString("0.00")
    m_strPortalY = CString("0.00")
    m_strPortalZ = CString("0.00")

    m_strPortalSector = CString("0")
    m_strPortalField = CString("0")

    m_CamTypeCombo.SetCurSel(0)

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def SetInfo(self) -> None:
    UpdateData()

    m_CamVelocity.Format("%.2f", dGET_WORLD_PARAM().WorldCamSpeedPerSec)

    CurCamPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    m_strPortalX.Format("%.2f", CurCamPos.x)
    m_strPortalY.Format("%.2f", CurCamPos.y)
    m_strPortalZ.Format("%.2f", CurCamPos.z)

    m_strPortalSector.Format("%d", dGETMGR().GetSectorIdx(CurCamPos))
    m_strPortalField .Format("%d", dGETMGR().GetFieldIdx(CurCamPos))

    UpdateData(False)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    UpdateData(True)

    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_PORTALX).m_hWnd and pMsg.wParam == VK_RETURN:
        pass  # TODO(snake): port the rest of this


    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_PORTALY).m_hWnd and pMsg.wParam == VK_RETURN:
        pass  # TODO(snake): port the rest of this


    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_PORTALZ).m_hWnd and pMsg.wParam == VK_RETURN:
        pass  # TODO(snake): port the rest of this


    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_CAM_FOV).m_hWnd and pMsg.wParam == VK_RETURN:
        UpdateData(True)

        CNtlWeControlUi.GetInstance().SetFov(RwReal(.atof(m_FOV.GetBuffer(0))))

    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_CAM_DIST).m_hWnd and pMsg.wParam == VK_RETURN:
        UpdateData(True)

        Temp = float(.atof(m_DistFromAvatar))
        CLAMP(Temp, 0.1, (dGET_WORLD_PARAM().WorldSectorSize / 2.0))
        m_DistFromAvatar.Format("%.2f", Temp)

        CNtlWeControlUi.GetInstance().SetZoomDist(RwReal(.atof(m_DistFromAvatar.GetBuffer(0))))

    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_CAM_VELOCITY).m_hWnd and pMsg.wParam == VK_RETURN:
        UpdateData(True)

        Temp = float(.atof(m_CamVelocity))
        CLAMP(Temp, 0.1, 200.0)

        CNtlWeControlUi.GetInstance().SetSpeed(Temp)
        dGET_WORLD_PARAM().WorldCamSpeedPerSec = Temp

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

def OnBnClickedCamTranslationGo(self) -> None:
    UpdateData(True)

    Pos2Move = [0.0, 0.0, 0.0]
    Pos2Move.x = (float).atof(m_strPortalX)
    Pos2Move.y = (float).atof(m_strPortalY)
    Pos2Move.z = (float).atof(m_strPortalZ)

    Max: "RwReal" = None
    Min: "RwReal" = None
    #Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) - 1);
    #Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) + 1);
    Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1)
    Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1)
    CLAMP(Pos2Move.x, Min, Max)
    #CLAMP(Pos2Move.y, -512, 512);
    CLAMP(Pos2Move.z, Min, Max)

    ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(Pos2Move)

    # force the camera to be free
    CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
    dGETFRM().m_pCameraPortal.SetCurCamMode(0)

    UpdateData(False)

def OnCbnSelchangeCameratypeCombo(self) -> None:
    CurSelIdx = m_CamTypeCombo.GetCurSel()

    CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlCamController(CurSelIdx))
    dGETFRM().m_pCameraPortal.SetCurCamMode(CurSelIdx)

def InitializeWorldData(self) -> "VOID":
    m_FOV.Format("%.2f", CNtlWeControlUi.GetInstance().GetFov())
    m_DistFromAvatar.Format("%.2f", CNtlWeControlUi.GetInstance().GetZoomDist())
    UpdateData(False)
def OnBnClickedSectorTranslationGo(self) -> None:
    UpdateData(True)

    iIdx = .atoi(m_strPortalSector)

    Pos2Move: "RwV3d" = None
    Pos2Move.x = RwReal((iIdx % dGET_WORLD_PARAM().WorldSectorNum) * dGET_WORLD_PARAM().WorldSectorSize - dGET_WORLD_PARAM().WorldSizeHalf)
    Pos2Move.y = 0
    Pos2Move.z = RwReal((iIdx / dGET_WORLD_PARAM().WorldSectorNum) * dGET_WORLD_PARAM().WorldSectorSize - dGET_WORLD_PARAM().WorldSizeHalf)

    Pos2Move.x += RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)
    Pos2Move.z += RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)

    Max: "RwReal" = None
    Min: "RwReal" = None
    Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1)
    Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1)
    CLAMP(Pos2Move.x, Min, Max)
    #CLAMP(Pos2Move.y, -512, 512);
    CLAMP(Pos2Move.z, Min, Max)

    ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(Pos2Move)

    # force the camera to be free
    CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
    dGETFRM().m_pCameraPortal.SetCurCamMode(0)

    UpdateData(False)

def OnBnClickedFieldTranslationGo(self) -> None:
    UpdateData(True)

    iIdx = .atoi(m_strPortalField)

    Pos2Move: "RwV3d" = None
    Pos2Move.x = RwReal((iIdx % dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize - dGET_WORLD_PARAM().WorldSizeHalf)
    Pos2Move.y = 0
    Pos2Move.z = RwReal((iIdx / dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize - dGET_WORLD_PARAM().WorldSizeHalf)

    Pos2Move.x += RwReal(dGET_WORLD_PARAM().WorldFieldSize / 2)
    Pos2Move.z += RwReal(dGET_WORLD_PARAM().WorldFieldSize / 2)

    Max: "RwReal" = None
    Min: "RwReal" = None
    Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1)
    Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1)
    CLAMP(Pos2Move.x, Min, Max)
    #CLAMP(Pos2Move.y, -512, 512);
    CLAMP(Pos2Move.z, Min, Max)

    ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(Pos2Move)

    # force the camera to be free
    CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
    dGETFRM().m_pCameraPortal.SetCurCamMode(0)

    UpdateData(False)
