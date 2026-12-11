# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformanceOcclusion.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformanceOcclusion.cpp` (542 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PalettePerformanceOcclusion.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)

from PalettePerformanceOcclusion import *  # noqa: F403 (it is fine)


# CPalettePerformanceOcclusion 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPalettePerformanceOcclusion::IDD, pParent)
        def m_strTriggerName(_T) -> ",":
            pass  # TODO(snake): port the rest of this
            #m_pOccluderCurrent = NULL;

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

    DDX_Text(pDX, IDC_POS_X, m_strPosX)
    DDX_Text(pDX, IDC_POS_Y, m_strPosY)
    DDX_Text(pDX, IDC_POS_Z, m_strPosZ)
    DDX_Text(pDX, IDC_ROT_X, m_strRotX)
    DDX_Text(pDX, IDC_ROT_Y, m_strRotY)
    DDX_Text(pDX, IDC_ROT_Z, m_strRotZ)
    DDX_Text(pDX, IDC_SCALE_X, m_strScaleX)
    DDX_Text(pDX, IDC_SCALE_Y, m_strScaleY)
    DDX_Text(pDX, IDC_SCALE_Z, m_strScaleZ)
    DDX_Text(pDX, IDC_TAP_S, m_strTapS)
    DDX_Text(pDX, IDC_TAP_R, m_strTapR)
    DDX_Text(pDX, IDC_TAP_T, m_strTapT)
    DDX_Control(pDX, IDC_PLANE_TYPE, m_cbOccluderPlaneType)
    #DDX_Control(pDX, IDC_PVS, m_cbPVS);
    #DDX_Control(pDX, IDC_PORTAL, m_cbPortal);
    DDX_Control(pDX, IDC_COMBO_FUNC, m_cbFuntionFlag)
    DDX_Text(pDX, IDC_TRIGGER_NAME, m_strTriggerName)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOccluderNew):
        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangePlaneType):
            #ON_BN_CLICKED(IDC_PVS, &CPalettePerformanceOcclusion::OnBnClickedPvs)
            #ON_BN_CLICKED(IDC_PORTAL, &CPalettePerformanceOcclusion::OnBnClickedPortal)
            def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeComboFunc):
                def END_MESSAGE_MAP():


                    # CPalettePerformanceOcclusion 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        # TODO:  여기에 추가 초기화 작업을 추가합니다.

                        return True  # return TRUE unless you set the focus to a control
                        # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_TRIGGER_NAME).m_hWnd:
            ApplyTriggerName()
        elif pMsg.hwnd == GetDlgItem(IDC_SCALE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SCALE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SCALE_Z).m_hWnd:
            ApplyScale()
        elif pMsg.hwnd == GetDlgItem(IDC_ROT_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Z).m_hWnd:
            ApplyRotate()
        elif pMsg.hwnd == GetDlgItem(IDC_TAP_S).m_hWnd:
            pOccluder = dGETHDL().m_pSelectedOccluder
            if dGETHDL().m_pSelectedOccluder:
                UpdateData(True)

                dGETHDL().m_ScalingValue = RwReal(atof(m_strTapS.GetBuffer(0)))

                if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
                    pOccluderQuad = pOccluder

                    pOccluderQuad.m_sOccluderSwap.vScale.x = dGETHDL().m_ScalingValue
                    pOccluderQuad.m_sOccluderSwap.vScale.y = dGETHDL().m_ScalingValue
                    pOccluderQuad.m_sOccluderSwap.vScale.z = dGETHDL().m_ScalingValue

                    pOccluderQuad.CalcOccluderData()
            UpdatePropertyData(pOccluder)
        elif pMsg.hwnd == GetDlgItem(IDC_TAP_R).m_hWnd:
            UpdateData(True)

            dGETHDL().m_RotationTabValue = RwReal(atof(m_strTapR.GetBuffer(0)))
        elif pMsg.hwnd == GetDlgItem(IDC_TAP_T).m_hWnd:
            UpdateData(True)

            dGETHDL().m_fObjMovementSensitivity = RwReal(atof(m_strTapT.GetBuffer(0)))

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
    UpdateData(True)

    m_cbOccluderPlaneType.ResetContent()
    m_cbOccluderPlaneType.InsertString(0, "ONESIDE")
    m_cbOccluderPlaneType.InsertString(1, "TWOSIDE")
    m_cbOccluderPlaneType.InsertString(2, "BILLBOARD")
    m_cbOccluderPlaneType.SetCurSel(0)

    m_strTapT.Format("%.2f", dGETHDL().m_fObjMovementSensitivity)
    m_strTapR.Format("%.2f", dGETHDL().m_RotationTabValue)
    m_strTapS.Format("%.2f", dGETHDL().m_ScalingValue)

    #m_cbPVS.SetCheck(FALSE);
    #m_cbPortal.SetCheck(FALSE);

    m_cbFuntionFlag.SetCurSel(0)

    UpdateData(False)

    SetPositionData(0.0, 0.0, 0.0)
    SetRotationData(0.0, 0.0, 0.0)
    SetScaleData(1.0, 1.0, 1.0)

    UpdatePropertyData(None)

def GetCreateParam(self) -> "SPLEntityCreateParam":
    if m_eOccluderType == EPLOCCLUDER_BASE:
        return None

    m_CreateParam.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
    m_CreateParam._pUserData = m_eOccluderType

    return &m_CreateParam

def UpdatePropertyData(self, pEntity) -> None:
    if pEntity == None or pEntity.GetClassType() != PLENTITY_OCCLUDER:
        EnableProperty(None)

        SetPositionData(0.0, 0.0, 0.0)
        SetScaleData(1.0, 1.0, 1.0)
        SetRotationData(0.0, 0.0, 0.0)
        SetPlaneTypeData(EPLOCCLUDER_PLANE_ONESIDE)
    else:
        pOccluder = pEntity
        match pOccluder.GetOccluderType():
            case EPLOCCLUDER_QUAD:
                pOccluderQuad = pOccluder
                vPos = pOccluderQuad.GetPosition()
                pvRot = &pOccluderQuad.m_sOccluderSwap.vRotate
                pvScale = &pOccluderQuad.m_sOccluderSwap.vScale

                if pEntity == dGET_BRUSH_ENTITY():
                    EnableProperty(None)
                else:
                    EnableProperty(POC_PROP_PLANE | POC_PROP_ROT_Y | POC_PROP_SCALE | POC_PROP_TAP)

                SetPositionData(vPos.x, vPos.y, vPos.z)
                SetScaleData(pvScale.x, pvScale.y, pvScale.z)
                SetRotationData(pvRot.x, pvRot.y, pvRot.z)
                SetPlaneTypeData(pOccluderQuad.GetOccluderPlaneType())
                SetTriggerNameData(pOccluderQuad.GetTriggerName())

                if pOccluderQuad.IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL):
                    m_cbFuntionFlag.SetCurSel(1)
                elif pOccluderQuad.IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
                    m_cbFuntionFlag.SetCurSel(2)
                else:
                    m_cbFuntionFlag.SetCurSel(3)

                #m_cbPVS.SetCheck((pOccluderQuad->IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS));
                #m_cbPortal.SetCheck(pOccluderQuad->IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL));
                m_eOccluderType = EPLOCCLUDER_QUAD

                break

def CreateOccluderQuad(self) -> "CNtlPLEntity":
    CreateParam: "SPLEntityCreateParam" = None

    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
    eOccluder = EPLOCCLUDER_QUAD

    CreateParam.pPos = vPos
    CreateParam._pUserData = eOccluder

    pPLOccluder = CNtlPLOccluder_Quad(GetSceneManager().CreateEntity(PLENTITY_OCCLUDER, None, CreateParam))
    DBO_ASSERT(pPLOccluder, "Entity create failed.")

    pPLOccluder.CalcOccluderData()
    return pPLOccluder

def EnableProperty(self, flag) -> None:
    UpdateData(True)

    GetDlgItem(IDC_PLANE_TYPE).EnableWindow(flag & POC_PROP_PLANE)
    GetDlgItem(IDC_COMBO_FUNC).EnableWindow(flag & POC_PROP_PLANE)
    GetDlgItem(IDC_TRIGGER_NAME).EnableWindow(flag & POC_PROP_PLANE)
    #GetDlgItem(IDC_PVS)->EnableWindow(flag & POC_PROP_PLANE);
    #GetDlgItem(IDC_PORTAL)->EnableWindow(flag & POC_PROP_PLANE);

    GetDlgItem(IDC_POS_X).EnableWindow(False/*flag & POC_PROP_POS*/)
    GetDlgItem(IDC_POS_Y).EnableWindow(False/*flag & POC_PROP_POS*/)
    GetDlgItem(IDC_POS_Z).EnableWindow(False/*flag & POC_PROP_POS*/)

    GetDlgItem(IDC_ROT_X).EnableWindow(flag & POC_PROP_ROT)
    GetDlgItem(IDC_ROT_Y).EnableWindow(flag & POC_PROP_ROT or flag & POC_PROP_ROT_Y)
    GetDlgItem(IDC_ROT_Z).EnableWindow(flag & POC_PROP_ROT)

    GetDlgItem(IDC_SCALE_X).EnableWindow(flag & POC_PROP_SCALE)
    GetDlgItem(IDC_SCALE_Y).EnableWindow(flag & POC_PROP_SCALE)
    GetDlgItem(IDC_SCALE_Z).EnableWindow(False/*flag & POC_PROP_SCALE*/)
    GetDlgItem(IDC_TAP_S).EnableWindow(flag & POC_PROP_SCALE)

    UpdateData(False)
def OnBnClickedOccluderNew(self) -> None:
    if dGETHDL().m_pSelectedOccluder:
        dGETHDL().m_pSelectedOccluder.SetToolUI(False)
        dGETHDL().m_pSelectedOccluder = None

    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    dGET_BRUSH_ENTITY() = CreateOccluderQuad()
    UpdatePropertyData(dGET_BRUSH_ENTITY())

def SetPositionData(self, x, y, z) -> None:
    UpdateData(True)

    m_strPosX.Format("%.2f", x)
    m_strPosY.Format("%.2f", y)
    m_strPosZ.Format("%.2f", z)

    UpdateData(False)

def SetRotationData(self, x, y, z) -> None:
    UpdateData(True)

    m_strRotX.Format("%.2f", x)
    m_strRotY.Format("%.2f", y)
    m_strRotZ.Format("%.2f", z)

    UpdateData(False)

def SetScaleData(self, x, y, z) -> None:
    UpdateData(True)

    m_strScaleX.Format("%.2f", x)
    m_strScaleY.Format("%.2f", y)
    m_strScaleZ.Format("%.2f", z)

    UpdateData(False)

def ApplyRotate(self) -> None:
    pOccluder = dGETHDL().m_pSelectedOccluder
    if pOccluder:
        UpdateData(True)

        vRot: "RwV3d" = None
        vRot.x = RwReal(.atof(m_strRotX.GetBuffer(0)))
        vRot.y = RwReal(.atof(m_strRotY.GetBuffer(0)))
        vRot.z = RwReal(.atof(m_strRotZ.GetBuffer(0)))

        if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
            pOccluderQuad = pOccluder

            pOccluderQuad.m_sOccluderSwap.vRotate = vRot

            pOccluderQuad.CalcOccluderData()
    UpdatePropertyData(pOccluder)

def ApplyScale(self) -> None:
    pOccluder = dGETHDL().m_pSelectedOccluder
    if pOccluder:
        UpdateData(True)

        vScale: "RwV3d" = None
        vScale.x = RwReal(.atof(m_strScaleX.GetBuffer(0)))
        vScale.y = RwReal(.atof(m_strScaleY.GetBuffer(0)))
        vScale.z = RwReal(.atof(m_strScaleZ.GetBuffer(0)))

        if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
            pOccluderQuad = pOccluder

            pOccluderQuad.m_sOccluderSwap.vScale = vScale

            pOccluderQuad.CalcOccluderData()
    UpdatePropertyData(pOccluder)

def SetPlaneTypeData(self, eType) -> None:
    UpdateData(True)

    match eType:
        case EPLOCCLUDER_PLANE_ONESIDE:
            m_cbOccluderPlaneType.SetCurSel(0)
        break
        case EPLOCCLUDER_PLANE_TWOSIDE:
            m_cbOccluderPlaneType.SetCurSel(1)
        break
        case EPLOCCLUDER_PLANE_BILLBOARD:
            m_cbOccluderPlaneType.SetCurSel(2)
        break

    UpdateData(False)

def ApplyPlaneType(self) -> None:
    pOccluder = dGETHDL().m_pSelectedOccluder
    if pOccluder:
        UpdateData(True)

        match m_cbOccluderPlaneType.GetCurSel():
            case 0:
                pOccluder.SetOccluderPlaneType(EPLOCCLUDER_PLANE_ONESIDE)
            break
            case 1:
                pOccluder.SetOccluderPlaneType(EPLOCCLUDER_PLANE_TWOSIDE)
            break
            case 2:
                pOccluder.SetOccluderPlaneType(EPLOCCLUDER_PLANE_BILLBOARD)
            break
        if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
            pOccluderQuad = pOccluder

            pOccluderQuad.CalcOccluderData()

    UpdatePropertyData(pOccluder)

def SetTriggerNameData(self, pName) -> None:
    UpdateData(True)

    m_strTriggerName = pName

    UpdateData(False)

def ApplyTriggerName(self) -> None:
    pOccluder = dGETHDL().m_pSelectedOccluder
    if pOccluder:
        UpdateData(True)

        if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
            pOccluderQuad = pOccluder

            pOccluderQuad.SetTriggerName(m_strTriggerName.GetBuffer())

    UpdatePropertyData(pOccluder)

def OnCbnSelchangePlaneType(self) -> None:
    ApplyPlaneType()

# void CPalettePerformanceOcclusion::OnBnClickedPvs()
# {
# 	CNtlPLOccluder_Base* pOccluder = dGETHDL()->m_pSelectedOccluder;
# 	if (pOccluder)
# 	{
# 		UpdateData(TRUE);
# 		if (pOccluder->GetOccluderType() == EPLOCCLUDER_QUAD)
# 		{
# 			CNtlPLOccluder_Quad* pOccluderQuad = (CNtlPLOccluder_Quad*)pOccluder;
#
# 			pOccluderQuad->SetOccluderPVS(m_cbPVS.GetCheck());
# 			pOccluderQuad->CalcOccluderData();
# 		}
# 	}
# 	UpdatePropertyData(pOccluder);
# }
#
# void CPalettePerformanceOcclusion::OnBnClickedPortal()
# {
# 	CNtlPLOccluder_Base* pOccluder = dGETHDL()->m_pSelectedOccluder;
# 	if (pOccluder)
# 	{
# 		UpdateData(TRUE);
# 		if (pOccluder->GetOccluderType() == EPLOCCLUDER_QUAD)
# 		{
# 			CNtlPLOccluder_Quad* pOccluderQuad = (CNtlPLOccluder_Quad*)pOccluder;
#
# 			pOccluderQuad->SetOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL, m_cbPortal.GetCheck());
# 		}
# 	}
# 	UpdatePropertyData(pOccluder);
# }

def OnCbnSelchangeComboFunc(self) -> None:
    pOccluder = dGETHDL().m_pSelectedOccluder
    if pOccluder:
        if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
            pOccluderQuad = pOccluder

            if m_cbFuntionFlag.GetCurSel() == -1:
                m_cbFuntionFlag.SetCurSel(0)

            match m_cbFuntionFlag.GetCurSel():
                case 0:  # Occluder // base funtion
                    pOccluderQuad.SetOccluderFuncFlag(0)
                break
                case 1:  # Portal
                    pOccluderQuad.SetOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL)
                break
                case 2:  # Pvs
                    pOccluderQuad.SetOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS)
                break
    UpdatePropertyData(pOccluder)
