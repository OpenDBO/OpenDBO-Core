# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteEffect.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteEffect.cpp` (314 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteEffect.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteEffect import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)


# CPaletteEffect dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteEffect::IDD, pParent)
        def m_strScale(_T) -> ",":
            def m_strRotateTab(_T) -> ",":
                def m_strTranslateTab(_T) -> ",":
                    def m_strVisibleDist(_T) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EFFECT_TREE, m_EffectTreeCtrl)
    DDX_Text(pDX, IDC_S_TAP_VALUE_EFFECT, m_strScale)
    DDX_Text(pDX, IDC_R_TAP_VALUE_EFFECT, m_strRotateTab)
    DDX_Text(pDX, IDC_TAP_MOVEMENT_EDIT_EFFECT, m_strTranslateTab)
    DDX_Control(pDX, IDC_SLIDER_VISIBLE_DIST, m_SliderVisibleDist)
    DDX_Text(pDX, IDC_EDIT_VISIBLE_DIST, m_strVisibleDist)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnTvnSelchangedEffectTree):
        def ON_WM_HSCROLL():
            def END_MESSAGE_MAP():


                # CPaletteEffect message handlers

                def CreateLeafNode(self, pName) -> None:
                    PrefixSrc = pName
                    PrefixObj = "obj_"
                    PrefixWrd = "wrd_"

                    if not PrefixSrc.compare(0, 4, PrefixObj):
                        TI: "TVINSERTSTRUCT" = None
                        TI.hParent = m_hRoot
                        TI.hInsertAfter = TVI_LAST
                        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
                        TI.item.iImage = 0
                        TI.item.iSelectedImage = 1
                        TI.item.pszText = LPSTR(pName)
                        m_EffectTreeCtrl.InsertItem(TI)
                    elif not PrefixSrc.compare(0, 4, PrefixWrd):
                        TI: "TVINSERTSTRUCT" = None
                        TI.hParent = m_hRootWorld
                        TI.hInsertAfter = TVI_LAST
                        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
                        TI.item.iImage = 0
                        TI.item.iSelectedImage = 1
                        TI.item.pszText = LPSTR(pName)
                        m_EffectTreeCtrl.InsertItem(TI)
                    else:
                        return

def InitializeWorldData(self) -> None:
    m_EffectTreeCtrl.DeleteAllItems()

    m_hRoot = m_EffectTreeCtrl.GetRootItem()

    # create root tree item
    TI: "TVINSERTSTRUCT" = None
    TI.hParent = TVI_ROOT
    TI.hInsertAfter = TVI_LAST
    TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    TI.item.iImage = 0
    TI.item.iSelectedImage = 1
    TI.item.pszText = "Object"
    m_hRoot = m_EffectTreeCtrl.InsertItem(TI)

    TI.hParent = TVI_ROOT
    TI.hInsertAfter = TVI_LAST
    TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    TI.item.iImage = 0
    TI.item.iSelectedImage = 1
    TI.item.pszText = "World"
    m_hRootWorld = m_EffectTreeCtrl.InsertItem(TI)

    # create leaf node
    pCheckEntity = None
    pPLProp: "CNtlResourceEffect" = None
    it: "CNtlPLPropertyContainer.MapProp.iterator" = None
    Props = CNtlPLPropertyContainer.GetInstance().Gets(PLENTITY_EFFECT)

    Pos = [-999.0, -999.0, -999.0]
    PLEntityCreateParam: "SPLEntityCreateParam" = None
    PLEntityCreateParam.pPos = Pos

    for it in range(Props.begin(), Props.end()):
        pPLProp = CNtlResourceEffect((*it).second)
        if not pPLProp.IsAutoDelete():
            CreateLeafNode(pPLProp.GetName())
    m_EffectTreeCtrl.Expand(m_hRoot, TVE_EXPAND)

    # object transform info.
    m_strTranslateTab.Format("%.2f", dGETHDL().m_EffectTransform[2])
    m_strRotateTab.Format("%.2f", dGETHDL().m_EffectTransform[1])
    m_strScale.Format("%.2f", dGETHDL().m_EffectTransform[0])

    m_SliderVisibleDist.SetRange(0, 512)

    UpdatePropertyData(None)

    UpdateData(False)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # Object transform info.
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_TAP_MOVEMENT_EDIT_EFFECT).m_hWnd:
            UpdateData(True)

            dGETHDL().m_EffectTransform[2] = RwReal(.atof(m_strTranslateTab.GetBuffer(0)))

    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_S_TAP_VALUE_EFFECT).m_hWnd:
            UpdateData(True)

            dGETHDL().m_EffectTransform[0] = RwReal(.atof(m_strScale.GetBuffer(0)))
            dGETHDL().SetScaling(1)

    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_R_TAP_VALUE_EFFECT).m_hWnd:
            UpdateData(True)

            dGETHDL().m_EffectTransform[1] = RwReal(.atof(m_strRotateTab.GetBuffer(0)))
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_EDIT_VISIBLE_DIST).m_hWnd:
            UpdateData(True)
            pEffect = dGETHDL().GetCurEffect()
            if pEffect:
                fVisibleDist = RwReal(.atof(m_strVisibleDist.GetBuffer(0)))
                CLAMP(fVisibleDist, 0, 512)
                pEffect.SetVisibleCullingDistance(fVisibleDist)

                UpdatePropertyData(pEffect)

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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  Add extra initialization here

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            ((AfxGetApp())).m_NtlWEApplication.m_pEventHandler.SetEffectsDummy(False)
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def OnTvnSelchangedEffectTree(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    hTreeItem = pNMTreeView.itemNew.hItem
    StrObjName = m_EffectTreeCtrl.GetItemText(hTreeItem)

    Pos = [-999.0, -999.0, -999.0]
    PLEntityCreateParam: "SPLEntityCreateParam" = None
    PLEntityCreateParam.pPos = Pos

    if m_hRoot == hTreeItem:
        return

    if m_EffectTreeCtrl.ItemHasChildren(hTreeItem):
        return

    # update display brush entity
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    dGET_BRUSH_ENTITY() = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_EFFECT, StrObjName.GetBuffer(0), PLEntityCreateParam))
    DBO_ASSERT(dGET_BRUSH_ENTITY(), "Entity create failed.")

    vDefP = [0.0, 0.0, 0.0]

    vDist: "RwV3d" = None
    vDist.x = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.x
    vDist.y = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.y
    vDist.z = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.z

    dGET_BRUSH_ENTITY().SetScale(1.0)
    dGET_BRUSH_ENTITY().SetRotate(0.0, 0.0, 0.0)
    dGET_BRUSH_ENTITY().SetPosition(vDist)

    UpdatePropertyData(dGET_BRUSH_ENTITY())

    dGET_CUR_PALETTE() = ePM_EFFECT

    *pResult = 0

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    if pScrollBar.GetSafeHwnd() == m_SliderVisibleDist.GetSafeHwnd():
        pEffect = dGETHDL().GetCurEffect()
        if pEffect:
            pEffect.SetVisibleCullingDistance(RwReal(m_SliderVisibleDist.GetPos()))
            UpdatePropertyData(pEffect)
    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def UpdatePropertyData(self, pPLEntity) -> None:
    pass  # TODO(snake): port the rest of this
    # 	if (!pPLEntity || pPLEntity->GetClassType() != PLENTITY_EFFECT)
    # 	{
    # 		GetDlgItem(IDC_EDIT_VISIBLE_DIST)->EnableWindow(FALSE);
    # 		GetDlgItem(IDC_SLIDER_VISIBLE_DIST)->EnableWindow(FALSE);
    #
    # 		return;
    # 	}
    #
    # 	GetDlgItem(IDC_EDIT_VISIBLE_DIST)->EnableWindow(TRUE);
    # 	GetDlgItem(IDC_SLIDER_VISIBLE_DIST)->EnableWindow(TRUE);
    #
    # 	m_strVisibleDist.Format("%.2f", pPLEntity->GetVisibleCullingDistance());
    # 	m_SliderVisibleDist.SetPos(static_cast<RwInt32>(pPLEntity->GetVisibleCullingDistance()));
    #
    # 	UpdateData(FALSE);
