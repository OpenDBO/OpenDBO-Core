# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDecalVolumeDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDecalVolumeDlg.cpp` (573 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteDecalVolumeDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from PaletteDecalVolumeDlg import *  # noqa: F403 (it is fine)


# PaletteDecalVolumeDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteDecalVolumeDlg::IDD, pParent)
        def m_strColorR(_T) -> ",":
            def m_strColorG(_T) -> ",":
                def m_strColorB(_T) -> ",":
                    def m_strColorA(_T) -> ",":
                        def m_strPositionX(_T) -> ",":
                            def m_strPositionY(_T) -> ",":
                                def m_strPositionZ(_T) -> ",":
                                    def m_strRotationX(_T) -> ",":
                                        def m_strRotationY(_T) -> ",":
                                            def m_strRotationZ(_T) -> ",":
                                                def m_strScaleX(_T) -> ",":
                                                    def m_strScaleY(_T) -> ",":
                                                        def m_strScaleZ(_T) -> ",":
                                                            def m_strAppendOffset(_T) -> ",":
                                                                def m_strVisibleDist(_T) -> ",":
                                                                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_ColourPicker(pDX, IDC_PICKER_DECAL_VOLUME, m_clrDiffuse)
    DDX_Control(pDX, IDC_PICKER_DECAL_VOLUME, m_cpDiffuse)
    DDX_Control(pDX, IDC_LISTBOX_DECAL, m_listDecalVolume)

    DDX_Text(pDX, IDC_COLOR_R, m_strColorR)
    DDX_Text(pDX, IDC_COLOR_G, m_strColorG)
    DDX_Text(pDX, IDC_COLOR_B, m_strColorB)
    DDX_Text(pDX, IDC_COLOR_A, m_strColorA)

    DDX_Text(pDX, IDC_POSITION_X, m_strPositionX)
    DDX_Text(pDX, IDC_POSITION_Y, m_strPositionY)
    DDX_Text(pDX, IDC_POSITION_Z, m_strPositionZ)

    DDX_Text(pDX, IDC_ROTATION_X, m_strRotationX)
    DDX_Text(pDX, IDC_ROTATION_Y, m_strRotationY)
    DDX_Text(pDX, IDC_ROTATION_Z, m_strRotationZ)

    DDX_Text(pDX, IDC_SCALE_X, m_strScaleX)
    DDX_Text(pDX, IDC_SCALE_Y, m_strScaleY)
    DDX_Text(pDX, IDC_SCALE_Z, m_strScaleZ)
    DDX_Control(pDX, IDC_COMBO_DECAL_VOLUME, m_cbDecalVolumeType)
    DDX_Text(pDX, IDC_APPEND_OFFSET, m_strAppendOffset)
    DDX_Text(pDX, IDC_VISIBLE_DIST, m_strVisibleDist)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListboxDecal):
                def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeComboDecalVolume):
                    def END_MESSAGE_MAP():


                        # PaletteDecalVolumeDlg 메시지 처리기입니다.

                        def OnInitDialog(self) -> "BOOL":
                            CDialog.OnInitDialog()


                            return True  # return TRUE unless you set the focus to a controldf
                            # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DECAL_VOLUME
            dGETHDL().DeleteAllPaletteDummies()

            break

    return CDialog.WindowProc(message, wParam, lParam)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_POSITION_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_POSITION_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_POSITION_Z).m_hWnd:
            ApplyPosition()
        elif pMsg.hwnd == GetDlgItem(IDC_COLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_B).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_A).m_hWnd:
            ApplyColor()
        elif pMsg.hwnd == GetDlgItem(IDC_ROTATION_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROTATION_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROTATION_Z).m_hWnd:
            ApplyRotation()
        elif pMsg.hwnd == GetDlgItem(IDC_SCALE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SCALE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SCALE_Z).m_hWnd:
            ApplyScale()
        elif pMsg.hwnd == GetDlgItem(IDC_APPEND_OFFSET).m_hWnd:
            ApplyAppendOffset()
        elif pMsg.hwnd == GetDlgItem(IDC_VISIBLE_DIST).m_hWnd:
            ApplyVisibleDst()

    # windows messages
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

    m_listDecalVolume.ResetContent()

    #CNtlWorldFieldManager*	pMgr		= dGETMGR();
    CntTex = 0

    finder: "CFileFind" = None
    bWorking = finder.FindFile(".\\texture\\ntlwe\\Decal\\*.dds")
    while bWorking:
        bWorking = finder.FindNextFile()

        if finder.IsDots() or finder.IsDirectory():
            continue

        m_listDecalVolume.InsertString(CntTex += 1, finder.GetFileTitle().GetBuffer(0))

    UpdatePropertyData(None)
    UpdateData(False)

def OnBnClickedOk(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    #OnOK();

def OnBnClickedCancel(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    #OnCancel();

def EnableDlg(self, uiFlags) -> None:
    UpdateData(True)

    GetDlgItem(IDC_PICKER_DECAL_VOLUME).EnableWindow(uiFlags & PDV_PROP_COLOR)
    GetDlgItem(IDC_COLOR_R).EnableWindow(uiFlags & PDV_PROP_COLOR)
    GetDlgItem(IDC_COLOR_G).EnableWindow(uiFlags & PDV_PROP_COLOR)
    GetDlgItem(IDC_COLOR_B).EnableWindow(uiFlags & PDV_PROP_COLOR)
    GetDlgItem(IDC_COLOR_A).EnableWindow(uiFlags & PDV_PROP_COLOR)

    GetDlgItem(IDC_POSITION_X).EnableWindow(uiFlags & PDV_PROP_POS)
    GetDlgItem(IDC_POSITION_Y).EnableWindow(uiFlags & PDV_PROP_POS)
    GetDlgItem(IDC_POSITION_Z).EnableWindow(uiFlags & PDV_PROP_POS)

    GetDlgItem(IDC_ROTATION_X).EnableWindow(uiFlags & PDV_PROP_ROT)
    GetDlgItem(IDC_ROTATION_Y).EnableWindow(uiFlags & PDV_PROP_ROT)
    GetDlgItem(IDC_ROTATION_Z).EnableWindow(uiFlags & PDV_PROP_ROT)

    GetDlgItem(IDC_SCALE_X).EnableWindow(uiFlags & PDV_PROP_SCALE)
    GetDlgItem(IDC_SCALE_Y).EnableWindow(uiFlags & PDV_PROP_SCALE)
    GetDlgItem(IDC_SCALE_Z).EnableWindow(uiFlags & PDV_PROP_SCALE)

    GetDlgItem(IDC_APPEND_OFFSET).EnableWindow(uiFlags & PDV_PROP_OFFSET)

    GetDlgItem(IDC_VISIBLE_DIST).EnableWindow(uiFlags & PDV_PROP_DIST)

    GetDlgItem(IDC_COMBO_DECAL_VOLUME).EnableWindow(uiFlags & PDV_PROP_MODE)

    UpdateData(False)

def UpdatePropertyData(self, pEntity) -> None:
    m_listDecalVolume.SetCurSel(-1)
    if not pEntity or pEntity.GetClassType() != PLENTITY_DECAL_VOLUME:
        EnableDlg(None)
        m_pPLDecalVolumeCur = None
        CNtlPLDecalVolume.SetToolUI(None)
        return

    m_pPLDecalVolumeCur = pEntity
    CNtlPLDecalVolume.SetToolUI(m_pPLDecalVolumeCur)

    SetColorData(m_pPLDecalVolumeCur.GetColor().red, m_pPLDecalVolumeCur.GetColor().green, m_pPLDecalVolumeCur.GetColor().blue)
    SetAlphaData(m_pPLDecalVolumeCur.GetColor().alpha)

    SetPositinData(m_pPLDecalVolumeCur.GetPosition())
    SetRotationData(*m_pPLDecalVolumeCur.GetRotate())
    SetScaleData(*m_pPLDecalVolumeCur.GetScale())
    SetDecalVolumeFlagsData(m_pPLDecalVolumeCur.GetDecalVolumeFlags())
    SetAppendOffsetData(m_pPLDecalVolumeCur.GetAppendOffset())
    SetVisibleDistData(m_pPLDecalVolumeCur.GetVisibleDist())

    EnableDlg(PDV_PROP_COLOR | PDV_PROP_POS | PDV_PROP_ROT | PDV_PROP_SCALE | PDV_PROP_OFFSET | PDV_PROP_DIST | PDV_PROP_MODE)

def GetCreateParam(self, pEntity) -> "SPLEntityCreateParam":
    if pEntity and pEntity.GetClassType() == PLENTITY_DECAL_VOLUME:
        pPLDecalVolume = pEntity

        m_sDecalCreateParam.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
        strcpy_s(m_sDecalCreateParam.acTextureName, dPL_DECAL_TEXTURE_NAME_LEN, pPLDecalVolume.GetTextureName())
        m_sDecalCreateParam.vRotation = *pPLDecalVolume.GetRotate()
        m_sDecalCreateParam.vScale = *pPLDecalVolume.GetScale()

        m_sDecalCreateParam.clrDiffuse = *pPLDecalVolume.GetColor()
        m_sDecalCreateParam.fAppendOffset = pPLDecalVolume.GetAppendOffset()
        m_sDecalCreateParam.fVisibleDist = pPLDecalVolume.GetVisibleDist()
        m_sDecalCreateParam.uiDecalVolumeFlags = pPLDecalVolume.GetDecalVolumeFlags()

        return &m_sDecalCreateParam
    return None

def SetColor(self, r, g, b) -> None:
    SetColorData( RwUInt8(r), RwUInt8(g), RwUInt8(b) )
    ApplyColor()

def SetColorData(self, r, g, b) -> None:
    UpdateData(True)

    m_strColorR.Format("%d", r)
    m_strColorG.Format("%d", g)
    m_strColorB.Format("%d", b)

    m_clrDiffuse = RGB(r, g, b)

    UpdateData(False)

def ApplyColor(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        clr: "RwRGBA" = None
        clr.alpha = RwUInt8(.atoi(m_strColorA.GetBuffer()))
        clr.red = RwUInt8(.atoi(m_strColorR.GetBuffer()))
        clr.green = RwUInt8(.atoi(m_strColorG.GetBuffer()))
        clr.blue = RwUInt8(.atoi(m_strColorB.GetBuffer()))

        CLAMP(clr.alpha, 0, 255)
        CLAMP(clr.red, 0, 255)
        CLAMP(clr.green, 0, 255)
        CLAMP(clr.blue, 0, 255)

        m_pPLDecalVolumeCur.SetColor(clr)
    UpdatePropertyData(m_pPLDecalVolumeCur)

def SetAlphaData(self, a) -> None:
    UpdateData(True)

    m_strColorA.Format("%d", a)

    UpdateData(False)

def SetPositinData(self, vPos) -> None:
    UpdateData(True)

    m_strPositionX.Format("%.2f", vPos.x)
    m_strPositionY.Format("%.2f", vPos.y)
    m_strPositionZ.Format("%.2f", vPos.z)

    UpdateData(False)

def ApplyPosition(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        vPos: "RwV3d" = None
        vPos.x = RwReal(.atof(m_strPositionX.GetBuffer()))
        vPos.y = RwReal(.atof(m_strPositionY.GetBuffer()))
        vPos.z = RwReal(.atof(m_strPositionZ.GetBuffer()))

        m_pPLDecalVolumeCur.SetPosition(vPos)
    UpdatePropertyData(m_pPLDecalVolumeCur)

def SetRotationData(self, vRot) -> None:
    UpdateData(True)

    m_strRotationX.Format("%.2f", vRot.x)
    m_strRotationY.Format("%.2f", vRot.y)
    m_strRotationZ.Format("%.2f", vRot.z)

    UpdateData(False)

def ApplyRotation(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        vRot: "RwV3d" = None
        vRot.x = RwReal(.atof(m_strRotationX.GetBuffer()))
        vRot.y = RwReal(.atof(m_strRotationY.GetBuffer()))
        vRot.z = RwReal(.atof(m_strRotationZ.GetBuffer()))

        m_pPLDecalVolumeCur.SetRotate(vRot.x, vRot.y, vRot.z)
    UpdatePropertyData(m_pPLDecalVolumeCur)

def SetScaleData(self, vScale) -> None:
    UpdateData(True)

    m_strScaleX.Format("%.2f", vScale.x)
    m_strScaleY.Format("%.2f", vScale.y)
    m_strScaleZ.Format("%.2f", vScale.z)

    UpdateData(False)

def ApplyScale(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        vScale: "RwV3d" = None
        vScale.x = RwReal(.atof(m_strScaleX.GetBuffer()))
        vScale.y = RwReal(.atof(m_strScaleY.GetBuffer()))
        vScale.z = RwReal(.atof(m_strScaleZ.GetBuffer()))

        m_pPLDecalVolumeCur.SetScale(vScale)
    UpdatePropertyData(m_pPLDecalVolumeCur)

def SetDecalVolumeFlagsData(self, uiFlags) -> None:
    UpdateData(True)

    if uiFlags == EPL_DECAL_VOLUME_FLAG_TERRAIN:
        m_cbDecalVolumeType.SetCurSel(0)
    elif uiFlags == EPL_DECAL_VOLUME_FLAG_OBJECT:
        m_cbDecalVolumeType.SetCurSel(1)
    elif uiFlags == (EPL_DECAL_VOLUME_FLAG_TERRAIN | EPL_DECAL_VOLUME_FLAG_OBJECT):
        m_cbDecalVolumeType.SetCurSel(2)
    else:
        m_cbDecalVolumeType.SetCurSel(-1)

    UpdateData(False)

def ApplyDecalVolumeFlags(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        match m_cbDecalVolumeType.GetCurSel():
            case 0:
                m_pPLDecalVolumeCur.SetDecalVolumeFlags(EPL_DECAL_VOLUME_FLAG_TERRAIN)
            break
            case 1:
                m_pPLDecalVolumeCur.SetDecalVolumeFlags(EPL_DECAL_VOLUME_FLAG_OBJECT)
            break
            case 2:
                m_pPLDecalVolumeCur.SetDecalVolumeFlags((EPL_DECAL_VOLUME_FLAG_TERRAIN | EPL_DECAL_VOLUME_FLAG_OBJECT))
            break
    UpdatePropertyData(m_pPLDecalVolumeCur)

def SetAppendOffsetData(self, fAppendOffset) -> None:
    UpdateData(True)

    m_strAppendOffset.Format("%.4f", fAppendOffset)

    UpdateData(False)

def ApplyAppendOffset(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        fTemp: "RwReal" = None
        fTemp = RwReal(.atof(m_strAppendOffset.GetBuffer()))

        m_pPLDecalVolumeCur.SetAppendOffset(fTemp)

    UpdatePropertyData(m_pPLDecalVolumeCur)

def SetVisibleDistData(self, fVisibleDist) -> None:
    UpdateData(True)

    m_strVisibleDist.Format("%.2f", fVisibleDist)

    UpdateData(False)

def ApplyVisibleDst(self) -> None:
    if m_pPLDecalVolumeCur:
        UpdateData(True)

        fTemp: "RwReal" = None
        fTemp = RwReal(.atof(m_strVisibleDist.GetBuffer()))

        m_pPLDecalVolumeCur.SetVisibleDist(fTemp)

    UpdatePropertyData(m_pPLDecalVolumeCur)

def OnLbnSelchangeListboxDecal(self) -> None:
    UpdateData(True)

    vPos: "RwV3d" = None
    strDecalTexName: "CString" = None

    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
    m_listDecalVolume.GetText(m_listDecalVolume.GetCurSel(), strDecalTexName)

    m_sDecalCreateParam.pPos = vPos
    strcpy_s(m_sDecalCreateParam.acTextureName, dPL_DECAL_TEXTURE_NAME_LEN, strDecalTexName.GetBuffer())

    # 	m_sDecalCreateParam.vRotation.x				= static_cast<RwReal>(atof(m_strRotX.GetBuffer(0)));
    # 	m_sDecalCreateParam.vRotation.y				= static_cast<RwReal>(atof(m_strRotY.GetBuffer(0)));
    # 	m_sDecalCreateParam.vRotation.z				= static_cast<RwReal>(atof(m_strRotZ.GetBuffer(0)));
    #
    # 	m_sDecalCreateParam.vScale.x				= static_cast<RwReal>(atof(m_strScaleX.GetBuffer(0)));
    # 	m_sDecalCreateParam.vScale.y				= static_cast<RwReal>(atof(m_strScaleY.GetBuffer(0)));
    # 	m_sDecalCreateParam.vScale.z				= static_cast<RwReal>(atof(m_strScaleZ.GetBuffer(0)));
    #
    # 	m_sDecalCreateParam.clrDiffuse.alpha		= static_cast<RwUInt8>(atoi(m_strColorA.GetBuffer(0)));
    # 	m_sDecalCreateParam.clrDiffuse.red			= static_cast<RwUInt8>(atoi(m_strColorR.GetBuffer(0)));
    # 	m_sDecalCreateParam.clrDiffuse.green		= static_cast<RwUInt8>(atoi(m_strColorG.GetBuffer(0)));
    # 	m_sDecalCreateParam.clrDiffuse.blue			= static_cast<RwUInt8>(atoi(m_strColorB.GetBuffer(0)));

    m_sDecalCreateParam.vRotation.x = 0.0
    m_sDecalCreateParam.vRotation.y = 0.0
    m_sDecalCreateParam.vRotation.z = 0.0

    m_sDecalCreateParam.vScale.x = 10.0
    m_sDecalCreateParam.vScale.y = 10.0
    m_sDecalCreateParam.vScale.z = 10.0

    m_sDecalCreateParam.clrDiffuse.alpha = 255
    m_sDecalCreateParam.clrDiffuse.red = 255
    m_sDecalCreateParam.clrDiffuse.green = 255
    m_sDecalCreateParam.clrDiffuse.blue = 255

    m_sDecalCreateParam.fAppendOffset = 0.01
    m_sDecalCreateParam.fVisibleDist = 300.0

    m_sDecalCreateParam.uiDecalVolumeFlags = EPL_DECAL_VOLUME_FLAG_TERRAIN

    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None
    dGET_BRUSH_ENTITY() = GetSceneManager().CreateEntity(PLENTITY_DECAL_VOLUME, None, m_sDecalCreateParam)
    DBO_ASSERT(dGET_BRUSH_ENTITY(), "Entity create failed.")

    UpdatePropertyData(dGET_BRUSH_ENTITY())

def OnCbnSelchangeComboDecalVolume(self) -> None:
    ApplyDecalVolumeFlags()
