# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDojoDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDojoDlg.cpp` (382 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteDojo.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from PaletteDojoDlg import *  # noqa: F403 (it is fine)

from NtlWorldEntityPreview import *  # noqa: F403 (it is fine)

# CPaletteDojoDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteDojoDlg::IDD, pParent)
        def m_strTapMovementEdit(_T) -> ",":
            def m_strRotTabValue(_T) -> ",":
                def m_StrScaleValue(_T) -> ",":
                    def m_CurDoodadScaleX(_T) -> ",":
                        def m_CurDoodadScaleY(_T) -> ",":
                            def m_CurDoodadScaleZ(_T) -> ",":
                                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TREE, m_TreeOrnament)
    DDX_Control(pDX, IDC_LIST_LEVEL, m_listLevel)
    DDX_Text(pDX, IDC_TAP_MOVEMENT_EDIT, m_strTapMovementEdit)
    DDX_Text(pDX, IDC_R_TAP_VALUE, m_strRotTabValue)
    DDX_Text(pDX, IDC_S_TAP_VALUE, m_StrScaleValue)
    DDX_Text(pDX, IDC_DOODAD_SCALE_X, m_CurDoodadScaleX)
    DDX_Text(pDX, IDC_DOODAD_SCALE_Y, m_CurDoodadScaleY)
    DDX_Text(pDX, IDC_DOODAD_SCALE_Z, m_CurDoodadScaleZ)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_NOTIFY(arg0, arg1, arg2):
                def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListLevel):
                    def END_MESSAGE_MAP():


                        # CPaletteDojoDlg 메시지 처리기입니다.

                        def PreTranslateMessage(self, pMsg) -> "BOOL":
                            # apply scaling only for one doodad
                            if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                                if pMsg.hwnd == GetDlgItem(IDC_DOODAD_SCALE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_DOODAD_SCALE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_DOODAD_SCALE_Z).m_hWnd:
                                    UpdateData(True)

                                    if dGETHDL().GetCurDojo():
                                        vScale: "RwV3d" = None
                                        vScale.x = RwReal(.atof(m_CurDoodadScaleX.GetBuffer(0)))
                                        vScale.y = RwReal(.atof(m_CurDoodadScaleY.GetBuffer(0)))
                                        vScale.z = RwReal(.atof(m_CurDoodadScaleZ.GetBuffer(0)))
                                        dGETHDL().GetCurDojo().SetScaleVector(vScale)

                            # Object transform info.
                            if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                                if pMsg.hwnd == GetDlgItem(IDC_TAP_MOVEMENT_EDIT).m_hWnd:
                                    UpdateData(True)

                                    dGETHDL().m_fObjMovementSensitivity = RwReal(.atof(m_strTapMovementEdit.GetBuffer(0)))

                            if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                                if pMsg.hwnd == GetDlgItem(IDC_S_TAP_VALUE).m_hWnd:
                                    UpdateData(True)

                                    dGETHDL().m_ScalingValue = RwReal(.atof(m_StrScaleValue.GetBuffer(0)))
                                    if dGETHDL().GetCurDojo():
                                        dGETHDL().GetCurDojo().SetScale(dGETHDL().m_ScalingValue)

                            if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                                if pMsg.hwnd == GetDlgItem(IDC_R_TAP_VALUE).m_hWnd:
                                    UpdateData(True)

                                    dGETHDL().m_RotationTabValue = RwReal(.atof(m_strRotTabValue.GetBuffer(0)))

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
    xmlLoad: "CNtlMTXml" = None
    sItemNode: "SItemNode" = None
    if xmlLoad.LoadTreeXML(L"Tool/ModelTool/TreeObject.XML", sItemNode):
        m_TreeOrnament.DeleteAllItems()
        InsertItemRecursive(sItemNode, None)

    m_hRoot = m_TreeOrnament.GetRootItem()

    m_TreeOrnament.Expand(m_hRoot, TVE_EXPAND)

    m_listLevel.ResetContent()

    m_listLevel.AddString("Level 1 Dojo")
    m_listLevel.AddString("Level 2 Dojo")
    m_listLevel.AddString("Level 3 Dojo")
    m_listLevel.AddString("Level 4 Dojo")
    m_listLevel.AddString("Level 5 Dojo")
    m_listLevel.AddString("Level 6 Dojo")
    m_listLevel.AddString("Level 7 Dojo")

    m_strTapMovementEdit.Format("%.2f", dGETHDL().m_fObjMovementSensitivity)
    m_strRotTabValue.Format("%.2f", dGETHDL().m_RotationTabValue)
    m_StrScaleValue.Format("%.2f", dGETHDL().m_ScalingValue)

    UpdatePropertyData(None)

    UpdateData(False)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)
def OnBnClickedOk(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    #OnOK();

def OnBnClickedCancel(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    #OnCancel();

def InsertItemRecursive(self, pItemNode, hParentItem) -> None:
    # 자신을 추가한다.
    sTvStruct: "TV_INSERTSTRUCT" = None
    sTvStruct.hParent = hParentItem
    sTvStruct.hInsertAfter = TVI_SORT
    sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    sTvStruct.item.pszText = pItemNode.strNodeName

    if pItemNode.eNodeType == NODE_SCIRPT:
        # 스크립트라면 자신을 추가하고 끝낸다.
        sTvStruct.item.iImage = 2
        sTvStruct.item.iSelectedImage = 2
        m_TreeOrnament.InsertItem(sTvStruct)
    else:  # 폴더라면 자식들을 재귀로 돈다.
        sTvStruct.item.iImage = 0
        sTvStruct.item.iSelectedImage = 0
        hItem = m_TreeOrnament.InsertItem(sTvStruct)

        for each(SItemNode* pChildNode in pItemNode.vecChildList)
            if pChildNode:
                InsertItemRecursive(pChildNode, hItem)

def OnTvnSelchangedTree(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    hTreeItem = pNMTreeView.itemNew.hItem
    StrObjName = m_TreeOrnament.GetItemText(hTreeItem)

    if m_hRoot == hTreeItem:
        return

    if m_TreeOrnament.ItemHasChildren(hTreeItem):
        return

    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    createParam: "SPLDojoCreateParam" = None
    createParam.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    createParam.iDojoID = -1
    createParam.fFadeInTime = 1.0
    createParam.fFadeOutTime= 1.0

    memset(createParam.acObjectName, 0, len(RwChar) * dPL_DOJO_RES_NAME_LEN * dPL_DOJO_MAX_LEVEL)
    memset(createParam.acEffectNameUp, 0, len(RwChar) * dPL_DOJO_RES_NAME_LEN * dPL_DOJO_MAX_LEVEL)
    memset(createParam.acEffectNameDown, 0, len(RwChar) * dPL_DOJO_RES_NAME_LEN * dPL_DOJO_MAX_LEVEL)

    for i in range(0, dPL_DOJO_MAX_LEVEL):
        sprintf_s(createParam.acObjectName[i], dPL_DOJO_RES_NAME_LEN, "%s", StrObjName.GetBuffer())

    dGET_BRUSH_ENTITY() = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_DOJO, None, createParam))
    DBO_ASSERT(dGET_BRUSH_ENTITY(), "Entity create failed.")

    pDojo = CNtlPLDojo(dGET_BRUSH_ENTITY())
    if pDojo.GetDojoObject():
        dGETHDL().m_pPreview.SetCameraAtObj(pDojo.GetDojoObject())

    UpdatePropertyData(dGET_BRUSH_ENTITY())

    *pResult = 0

def UpdatePreview(self) -> "VOID":
    rt: "RECT" = None
    pt: "POINT" = None

    GetWindowRect(rt)
    GetCursorPos(pt)

    if pt.x > rt.left and pt.x < rt.right and pt.y > rt.top and pt.y < rt.bottom:
        if dGET_BRUSH_ENTITY():
            pDojo = CNtlPLDojo(dGET_BRUSH_ENTITY())
            if pDojo.GetDojoObject():
                OldPos = pDojo.GetDojoObject().GetPosition()

                CurPos = [0.0, 0.0, 0.0]
                pDojo.GetDojoObject().SetPosition(CurPos)

                dGETHDL().m_pPreview.Update(pDojo.GetDojoObject())

                pDojo.GetDojoObject().SetPosition(OldPos)

def RenderPreview(self) -> "VOID":
    rt: "RECT" = None
    pt: "POINT" = None

    GetWindowRect(rt)
    GetCursorPos(pt)

    if pt.x > rt.left and pt.x < rt.right and pt.y > rt.top and pt.y < rt.bottom:
        if dGET_BRUSH_ENTITY():
            dGETHDL().m_pPreview.Render()
def OnLbnSelchangeListLevel(self) -> None:
    if m_listLevel.GetCurSel() != -1 and m_pPLDojoCur:
        if strlen(m_pPLDojoCur.GetResObjectName(m_listLevel.GetCurSel())):
            m_pPLDojoCur.SetLevel(m_listLevel.GetCurSel())
        else:
            AfxMessageBox("Invalid ResourceName.")
            m_listLevel.SetCurSel(-1)


def UpdatePropertyData(self, pEntity) -> None:
    if not pEntity or pEntity.GetClassType() != PLENTITY_DOJO:
        m_pPLDojoCur = None
        m_listLevel.SetCurSel(-1)
        GetDlgItem(IDC_LIST_LEVEL).EnableWindow(False)
    else:
        m_pPLDojoCur = pEntity
        m_listLevel.SetCurSel(m_pPLDojoCur.GetLevel())
        GetDlgItem(IDC_LIST_LEVEL).EnableWindow(True)

        pScale = m_pPLDojoCur.GetScaleVector()

        m_CurDoodadScaleX.Format("%.2f", pScale.x)
        m_CurDoodadScaleY.Format("%.2f", pScale.y)
        m_CurDoodadScaleZ.Format("%.2f", pScale.z)
    UpdateData(False)

def GetCreateParam(self, pEntity) -> "SPLDojoCreateParam":
    if pEntity and pEntity.GetClassType() == PLENTITY_DOJO:
        pPLDojo = pEntity

        m_sDojoCreateParam.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
        m_sDojoCreateParam._pUserData = None

        m_sDojoCreateParam.iDojoID = pPLDojo.GetDojoID()
        m_sDojoCreateParam.fFadeInTime = pPLDojo.GetFadeInTime()
        m_sDojoCreateParam.fFadeOutTime = pPLDojo.GetFadeOutTime()

        for i in range(0, dPL_DOJO_MAX_LEVEL):
            memcpy(m_sDojoCreateParam.acObjectName[i], pPLDojo.GetResObjectName(i), len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            memcpy(m_sDojoCreateParam.acEffectNameUp[i], pPLDojo.GetResEffectNameUp(i), len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            memcpy(m_sDojoCreateParam.acEffectNameDown[i], pPLDojo.GetResEffectNameDown(i), len(RwChar) * dPL_DOJO_RES_NAME_LEN)

        return &m_sDojoCreateParam
    return None
