# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteLightMode.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteLightMode.cpp` (515 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteLightObject.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLLight import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)

from PaletteLightMode import *  # noqa: F403 (it is fine)

from WorldViewDlg import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from UpdateEvent import *  # noqa: F403 (it is fine)

# CPaletteLightObject 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteLightMode::IDD, pParent)
        def m_strColorR(_T) -> ",":
            def m_strColorG(_T) -> ",":
                def m_strColorB(_T) -> ",":
                    def m_strRotX(_T) -> ",":
                        def m_strRotY(_T) -> ",":
                            def m_strRotZ(_T) -> ",":
                                def m_pLightModeCur(arg0) -> ",":
                                    def m_pLightModeSel(arg0) -> ",":
                                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def InitLightModeData(self) -> None:
    for i in range(0, 3):
        m_sLightModeData[i].rgbafColor.alpha= 1.0
        m_sLightModeData[i].rgbafColor.red = 0.0
        m_sLightModeData[i].rgbafColor.green= 0.0
        m_sLightModeData[i].rgbafColor.blue = 0.0

        # 		m_sLightModeData[i].vPosision.x		= 0.0f;
        # 		m_sLightModeData[i].vPosision.y		= 0.0f;
        # 		m_sLightModeData[i].vPosision.z		= 0.0f;

        m_sLightModeData[i].vRotation.x = 0.0
        m_sLightModeData[i].vRotation.y = 0.0
        m_sLightModeData[i].vRotation.z = 0.0

        GetSceneManager().GetWorld().GetWorldFieldMgr().GetNtlPLLight().SetRpLightDirectinalColor(i, m_sLightModeData[i].rgbafColor)
        GetSceneManager().GetWorld().GetWorldFieldMgr().GetNtlPLLight().SetRpLightDirectinalAngle(i, m_sLightModeData[i].vRotation)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIGHTMODE_PICKER, m_clrPicker)
    DDX_ColourPicker(pDX, IDC_LIGHTMODE_PICKER, m_clrDiffuser)

    DDX_Control(pDX, IDC_LIST_LIGHT, m_LightType)
    DDX_Text(pDX, IDC_EDIT_COLOR_R, m_strColorR)
    DDX_Text(pDX, IDC_EDIT_COLOR_G, m_strColorG)
    DDX_Text(pDX, IDC_EDIT_COLOR_B, m_strColorB)
    DDX_Text(pDX, IDC_EDIT_ANGLE_X, m_strRotX)
    DDX_Text(pDX, IDC_EDIT_ANGLE_Y, m_strRotY)
    DDX_Text(pDX, IDC_EDIT_ANGLE_Z, m_strRotZ)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListLight):
        def ON_BN_CLICKED(arg0, OnBnClickedButtonGet):
            def ON_BN_CLICKED(arg0, OnBnClickedButtonSet):
                def ON_BN_CLICKED(arg0, OnBnClickedRadioReal):
                    def ON_BN_CLICKED(arg0, OnBnClickedRadioDummy):
                        def END_MESSAGE_MAP():


                            # PaletteLightObject 메시지 처리기입니다.

                            def InitializeWorldData(self) -> "VOID":
                                UpdateData(True)

                                InitLightModeData()
                                MoveCameraAtLightModeData()

                                m_LightType.ResetContent()
                                m_LightType.InsertString(0, "1.Directional Light")
                                m_LightType.InsertString(1, "2.Directional Light")
                                m_LightType.InsertString(2, "3.Directional Light")

                                m_pLightModeCur = None
                                m_pLightModeSel = None

                                UpdateData(False)

                                pButton = None
                                pButton = GetDlgItem(IDC_RADIO_REAL); pButton.SetCheck(True)
                                pButton = GetDlgItem(IDC_RADIO_DUMMY); pButton.SetCheck(False)

                                SetColorData(0, 0, 0)
                                SetRotationData(0.0, 0.0, 0.0)

                                UpdatePropertyData(None)

def GetLightModeDataReal(self) -> None:
    if dGETFRM().m_pWorldViewDlg.GetBlockMode() != EBLOCK_MODE_BLOCK:
        AfxMessageBox("worldview please change selectmode block.")
        return

    RwInt32 iNumX, iNumY
    dGETFRM().m_pWorldViewDlg.GetSelectBlockNum(iNumX, iNumY)
    if dGETFRM().m_pWorldViewDlg.IsSelectEmpty() or iNumX * iNumY != 1:
        AfxMessageBox("please select single block.")
        return

    vPos = dGETFRM().m_pWorldViewDlg.GetSelectBlockMidPos()
    pWFMgr = dGETMGR()
    sNtlFieldProp: "sNTL_FIELD_PROP" = None

    pWFMgr.GetAFieldProp(vPos, sNtlFieldProp)
    for i in range(0, 3):
        m_sLightModeData[i].vRotation = sNtlFieldProp._AngLightDirectional[i]
        m_sLightModeData[i].rgbafColor = sNtlFieldProp._ClrLightDirectional[i]

        UpdateRpLight(m_sLightModeData[i])

def GetLightModeDataDummy(self) -> None:
    for i in range(0, 3):
        pNtlPLLightObject = CNtlWorldRpLightManager.GetInstance().GetStaticDummy(i)
        m_sLightModeData[i].vRotation = *pNtlPLLightObject.GetRotate()
        m_sLightModeData[i].rgbafColor = pNtlPLLightObject.GetColor()

        UpdateRpLight(m_sLightModeData[i])

def SetLightModeDataReal(self) -> None:
    if dGETFRM().m_pWorldViewDlg.IsSelectEmpty():
        AfxMessageBox("please select block.")
        return

    RwV3d vSup, vInf
    dGETFRM().m_pWorldViewDlg.GetSelectBlockPos(vSup, vInf)
    vInf.x += RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vInf.z += RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vSup.x -= RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vSup.z -= RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)

    pWFMgr = dGETMGR()
    sNtlFieldProp: "sNTL_FIELD_PROP" = None

    while True:  # was: for(RwReal z = vInf.z; z <= vSup.z; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = vInf.x; x <= vSup.x; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z

            if pWFMgr.GetAFieldProp(vPos, sNtlFieldProp):
                for i in range(0, 3):
                    sNtlFieldProp._AngLightDirectional[i] = m_sLightModeData[i].vRotation
                    sNtlFieldProp._ClrLightDirectional[i] = m_sLightModeData[i].rgbafColor

                pWFMgr.SetAFieldProp(vPos, sNtlFieldProp, eNFP_LIGHT)

def SetLightModeDataDummy(self) -> None:
    for i in range(0, 3):
        pNtlPLLightObject = CNtlWorldRpLightManager.GetInstance().GetStaticDummy(i)
        pNtlPLLightObject.SetRotate(m_sLightModeData[i].vRotation.x, m_sLightModeData[i].vRotation.y, m_sLightModeData[i].vRotation.z)
        pNtlPLLightObject.SetColor(m_sLightModeData[i].rgbafColor)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_B).m_hWnd:
            ApplyColor()
        elif pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Z).m_hWnd:
            ApplyRotate()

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
            GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def EnableDlg(self, bEnable) -> None:
    UpdateData(True)

    GetDlgItem(IDC_LIGHTMODE_PICKER).EnableWindow(bEnable)
    GetDlgItem(IDC_EDIT_COLOR_R).EnableWindow(bEnable)
    GetDlgItem(IDC_EDIT_COLOR_G).EnableWindow(bEnable)
    GetDlgItem(IDC_EDIT_COLOR_B).EnableWindow(bEnable)

    GetDlgItem(IDC_EDIT_ANGLE_X).EnableWindow(bEnable)
    GetDlgItem(IDC_EDIT_ANGLE_Y).EnableWindow(bEnable)
    GetDlgItem(IDC_EDIT_ANGLE_Z).EnableWindow(bEnable)

    UpdateData(False)

def UpdatePropertyData(self, pLightModeData) -> None:
    SetLightData(-1)
    if not pLightModeData:
        m_pLightModeSel = None

        EnableDlg(False)
        return

    m_pLightModeSel = pLightModeData
    for i in range(0, 3):
        if pLightModeData == m_sLightModeData[i]:
            SetLightData(i)

            clr: "RwRGBA" = None
            RwRGBAFromRwRGBAReal(clr, pLightModeData.rgbafColor)
            SetColorData(clr.red, clr.green, clr.blue)
            SetRotationData(pLightModeData.vRotation.x, pLightModeData.vRotation.y, pLightModeData.vRotation.z)

            EnableDlg(True)

def SetColor(self, r, g, b) -> None:
    SetColorData( RwUInt8(r), RwUInt8(g), RwUInt8(b) )
    ApplyColor()

def SetColorData(self, r, g, b) -> None:
    UpdateData(True)

    m_strColorR.Format("%d", r)
    m_strColorG.Format("%d", g)
    m_strColorB.Format("%d", b)

    m_clrDiffuser = RGB(r, g, b)

    UpdateData(False)

def SetLightData(self, iIdx) -> None:
    UpdateData(True)

    m_LightType.SetCurSel(iIdx)

    UpdateData(False)

def SetRotationData(self, x, y, z) -> None:
    UpdateData(True)

    m_strRotX.Format("%.2f", x)
    m_strRotY.Format("%.2f", y)
    m_strRotZ.Format("%.2f", z)

    UpdateData(False)

def OnLbnSelchangeListLight(self) -> None:
    # 	if (dGET_BRUSH_ENTITY())
    # 	{
    # 		GetSceneManager()->DeleteEntity(dGET_BRUSH_ENTITY());
    # 		dGET_BRUSH_ENTITY() = NULL;
    # 	}
    # 	m_pLightModeCur = NULL;
    m_pLightModeSel = m_sLightModeData[m_LightType.GetCurSel()]
    UpdatePropertyData(m_pLightModeSel)

def ApplyColor(self) -> None:
    if m_pLightModeSel:
        UpdateData(True)

        clr: "RwRGBA" = None
        clr.alpha = 255
        clr.red = RwUInt8(.atoi(m_strColorR.GetBuffer(0)))
        clr.green = RwUInt8(.atoi(m_strColorG.GetBuffer(0)))
        clr.blue = RwUInt8(.atoi(m_strColorB.GetBuffer(0)))

        CLAMP(clr.red, 0, 255)
        CLAMP(clr.green, 0, 255)
        CLAMP(clr.blue, 0, 255)

        RwRGBARealFromRwRGBA(m_pLightModeSel.rgbafColor, clr)

        UpdateRpLight(m_pLightModeSel)
    UpdatePropertyData(m_pLightModeSel)

def UpdateRpLight(self, pLightModeData) -> None:
    for i in range(0, 3):
        if pLightModeData == m_sLightModeData[i]:
            GetSceneManager().GetWorld().GetWorldFieldMgr().GetNtlPLLight().SetRpLightDirectinalAngle(i, m_sLightModeData[i].vRotation)
            GetSceneManager().GetWorld().GetWorldFieldMgr().GetNtlPLLight().SetRpLightDirectinalColor(i, m_sLightModeData[i].rgbafColor)

def ApplyRotate(self) -> None:
    if m_pLightModeSel:
        UpdateData(True)

        m_pLightModeSel.vRotation.x = RwReal(.atof(m_strRotX.GetBuffer(0)))
        m_pLightModeSel.vRotation.y = RwReal(.atof(m_strRotY.GetBuffer(0)))
        m_pLightModeSel.vRotation.z = RwReal(.atof(m_strRotZ.GetBuffer(0)))

        CLAMP(m_pLightModeSel.vRotation.x, 0.0, 360.0)
        CLAMP(m_pLightModeSel.vRotation.y, 0.0, 360.0)
        CLAMP(m_pLightModeSel.vRotation.z, 0.0, 360.0)

        UpdateRpLight(m_pLightModeSel)
    UpdatePropertyData(m_pLightModeSel)

def Render(self) -> None:
    for i in range(0, 3):
        CNtlWorldRpLightManager.GetInstance().RenderLightMode(m_sLightModeData[i], (m_sLightModeData[i] == m_pLightModeSel))

def Pick(self) -> "SLightModeData":
    pLightModeData = None
    fResultDist = RwRealMAXVAL
    for i in range(0, 6):
        fDist = RwRealMAXVAL
        if CNtlWorldRpLightManager.GetInstance().PickLightMode(m_sLightModeData[i], fDist):
            if fDist < fResultDist:
                fResultDist = fDist
                pLightModeData = m_sLightModeData[i]

    return pLightModeData
def OnBnClickedButtonGet(self) -> None:
    pButton = GetDlgItem(IDC_RADIO_REAL)
    if pButton.GetCheck():
        GetLightModeDataReal()
    else:
        GetLightModeDataDummy()
    MoveCameraAtLightModeData()
    UpdatePropertyData(None)

def OnBnClickedButtonSet(self) -> None:
    pButton = GetDlgItem(IDC_RADIO_REAL)
    if pButton.GetCheck():
        SetLightModeDataReal()
    else:
        SetLightModeDataDummy()
    UpdatePropertyData(None)

def OnBnClickedRadioReal(self) -> None:
    InitLightModeData()
    #MoveCameraAtLightModeData();
    UpdatePropertyData(None)

def OnBnClickedRadioDummy(self) -> None:
    InitLightModeData()
    #MoveCameraAtLightModeData();
    UpdatePropertyData(None)

def MoveCameraAtLightModeData(self) -> None:
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    pvCameraAt = RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    pvCameraRight = RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    pvCameraUp = RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    fAngle = 25.0
    fSize = 32.0

    for i in range(0, 3):
        RwV3d vdRight, vdUp, vdAt
        RwReal fCosValue, fSinValue, fAngleD

        fCosValue = (RwCos(i * 2 * rwPI / 3) * RwSin(fAngle))
        fSinValue = (RwSin(i * 2 * rwPI / 3) * RwSin(fAngle))
        fAngleD = (RwCos(fAngle))

        RwV3dScale(vdUp, pvCameraUp, fSinValue * fSize)
        RwV3dScale(vdRight, pvCameraRight, fCosValue * fSize)
        RwV3dScale(vdAt, pvCameraAt, fAngleD * fSize)

        m_sLightModeData[i].vPosision = *pvCameraPos
        m_sLightModeData[i].vPosision.x = pvCameraPos.x + vdAt.x + vdUp.x + vdRight.x
        m_sLightModeData[i].vPosision.y = pvCameraPos.y + vdAt.y + vdUp.y + vdRight.y
        m_sLightModeData[i].vPosision.z = pvCameraPos.z + vdAt.z + vdUp.z + vdRight.z
