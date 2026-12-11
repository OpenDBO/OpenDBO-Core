# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteOrnament.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteOrnament.cpp` (591 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteOrnament.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)

from RtLTMap import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from PaletteOrnament import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlMTXml import *  # noqa: F403 (it is fine)
from NtlWorldEntityPreview import *  # noqa: F403 (it is fine)

# CPaletteOrnament 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteOrnament::IDD, pParent)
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
    DDX_Text(pDX, IDC_TAP_MOVEMENT_EDIT, m_strTapMovementEdit)
    DDX_Text(pDX, IDC_R_TAP_VALUE, m_strRotTabValue)
    DDX_Text(pDX, IDC_S_TAP_VALUE, m_StrScaleValue)
    DDX_Text(pDX, IDC_DOODAD_SCALE_X, m_CurDoodadScaleX)
    DDX_Text(pDX, IDC_DOODAD_SCALE_Y, m_CurDoodadScaleY)
    DDX_Text(pDX, IDC_DOODAD_SCALE_Z, m_CurDoodadScaleZ)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, arg2):
        def ON_WM_ACTIVATE():
            def ON_WM_WINDOWPOSCHANGING():
                def END_MESSAGE_MAP():

                    def PreTranslateMessage(self, pMsg) -> "BOOL":
                        # apply scaling only for one doodad
                        if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                            if pMsg.hwnd == GetDlgItem(IDC_DOODAD_SCALE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_DOODAD_SCALE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_DOODAD_SCALE_Z).m_hWnd:
                                UpdateData(True)

                                dGETHDL().SetScaleCurDoodad(RwReal(.atof(m_CurDoodadScaleX.GetBuffer(0))), RwReal(.atof(m_CurDoodadScaleY.GetBuffer(0))), RwReal(.atof(m_CurDoodadScaleZ.GetBuffer(0))))


                        # Object transform info.
                        if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                            if pMsg.hwnd == GetDlgItem(IDC_TAP_MOVEMENT_EDIT).m_hWnd:
                                UpdateData(True)

                                dGETHDL().m_fObjMovementSensitivity = RwReal(.atof(m_strTapMovementEdit.GetBuffer(0)))

                        if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                            if pMsg.hwnd == GetDlgItem(IDC_S_TAP_VALUE).m_hWnd:
                                UpdateData(True)

                                dGETHDL().m_ScalingValue = RwReal(.atof(m_StrScaleValue.GetBuffer(0)))
                                dGETHDL().SetScaling()

                        if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                            if pMsg.hwnd == GetDlgItem(IDC_R_TAP_VALUE).m_hWnd:
                                UpdateData(True)

                                dGETHDL().m_RotationTabValue = RwReal(.atof(m_strRotTabValue.GetBuffer(0)))

                        # windows messages
                        if pMsg.message == WM_KEYDOWN:
                            match pMsg.wParam:
                                case 'R':
                                    pass  # TODO(snake): port the rest of this
                                    #dGETHDL()->m_pPreview->m_Rot.x += 3.3f;
                                break

                                case 'T':
                                    pass  # TODO(snake): port the rest of this
                                    #dGETHDL()->m_pPreview->m_Rot.x -= 3.3f;
                                break

                                case VK_ADD:
                                    pCam = dGETHDL().m_pPreview.GetCamera()
                                    pCamFrame = RwCameraGetFrame(pCam)
                                    pM = RwFrameGetMatrix(pCamFrame)
                                    pos = *RwMatrixGetPos(pM)
                                    invPos: "RwV3d" = None

                                    RwV3dNegate(invPos, pos)
                                    RwFrameTranslate(pCamFrame, invPos, rwCOMBINEPOSTCONCAT)

                                    RwV3dIncrementScaled(pos, RwMatrixGetAt(pM), 1.0)
                                    RwFrameTranslate(pCamFrame, pos, rwCOMBINEPOSTCONCAT)
                                break

                                case VK_SUBTRACT:
                                    pCam = dGETHDL().m_pPreview.GetCamera()
                                    pCamFrame = RwCameraGetFrame(pCam)
                                    pM = RwFrameGetMatrix(pCamFrame)
                                    pos = *RwMatrixGetPos(pM)
                                    invPos: "RwV3d" = None

                                    RwV3dNegate(invPos, pos)
                                    RwFrameTranslate(pCamFrame, invPos, rwCOMBINEPOSTCONCAT)

                                    RwV3dIncrementScaled(pos, RwMatrixGetAt(pM), -1.0)
                                    RwFrameTranslate(pCamFrame, pos, rwCOMBINEPOSTCONCAT)
                                break

                                case VK_ESCAPE:
                                    return True
                                    break
                                case VK_RETURN:
                                    return True
                                    break
                                case _:
                                    break
                        return CDialog.PreTranslateMessage(pMsg)

def CreateLeafNode(self, pName, hTreeItem) -> None:
    TI: "TVINSERTSTRUCT" = None
    TI.hParent = hTreeItem
    TI.hInsertAfter = TVI_LAST
    TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    TI.item.iImage = 0
    TI.item.iSelectedImage = 1
    TI.item.pszText = LPSTR(pName)
    m_TreeOrnament.InsertItem(TI)

def GetItemByName(self, szItemName, hItem) -> "HTREEITEM":
    while hItem:
        sItemText = m_TreeOrnament.GetItemText(hItem)

        if sItemText == szItemName:
            return hItem

        if m_TreeOrnament.ItemHasChildren(hItem):
            hResultItem = GetItemByName(szItemName, m_TreeOrnament.GetChildItem(hItem))
            if hResultItem != None:
                return hResultItem

        hItem = m_TreeOrnament.GetNextSiblingItem(hItem)
    return None

def InitializeWorldData(self) -> None:
    USES_CONVERSION

    xmlLoad: "CNtlMTXml" = None
    sItemNode: "SItemNode" = None
    if xmlLoad.LoadTreeXML(L"Tool/ModelTool/TreeObject.XML", sItemNode):
        m_TreeOrnament.DeleteAllItems()
        InsertItemRecursive(sItemNode, None)

    m_hRoot = m_TreeOrnament.GetRootItem()
    #
    # // create root tree item
    # TVINSERTSTRUCT TI;
    # TI.hParent				= TVI_ROOT;
    # TI.hInsertAfter			= TVI_LAST;
    # TI.item.mask			= TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE;
    # TI.item.iImage			= 0;
    # TI.item.iSelectedImage	= 1;
    # TI.item.pszText			= "ornament map objects";
    # m_hRoot					= m_TreeOrnament.InsertItem(&TI);
    #
    # // create first category tree item
    # char Indices[dNTL_ORNAMENT_OBJ_NUM][MAX_PATH] = {	"Construction_Shop",
    # "Construction_Building",
    # "Construction_Road",
    # "Construction_Wall",
    # "Landscape_Game",
    # "Landscape_Life",
    # "Landscape_Sight",
    # "Matter_Tool",
    # "Matter_Carry",
    # "Nature_Tree",
    # "Nature_Grass",
    # "Nature_Rock",
    # "Nature_Animal"};
    #
    # // create first category
    # for(int i = 0; i < dNTL_ORNAMENT_OBJ_NUM; ++i)
    # {
    # TI.hParent				= m_hRoot;
    # TI.hInsertAfter			= TVI_LAST;
    # TI.item.mask			= TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE;
    # TI.item.iImage			= 0;
    # TI.item.iSelectedImage	= 1;
    # TI.item.pszText			= Indices[i];
    # m_hCat0TreeItem[i]		= m_TreeOrnament.InsertItem(&TI);
    # }
    #
    # // create leaf node
    # CNtlPLObjectProperty *pPLObjProp;
    # CNtlPLPropertyContainer::MapProp::iterator it;
    # CNtlPLPropertyContainer::MapProp& Props = CNtlPLPropertyContainer::GetInstance()->Gets(PLENTITY_OBJECT);
    #
    # for(it = Props.begin(); it != Props.end(); it++)
    # {
    # pPLObjProp	= reinterpret_cast<CNtlPLObjectProperty *>((*it).second);
    #
    # switch(pPLObjProp->GetCategory())
    # {
    # case E_OBJECT_CATEGORY_CONSTRUCTION_SHOP:		CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[0]);	break;
    # case E_OBJECT_CATEGORY_CONSTRUCTION_BUILDING:	CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[1]);	break;
    # case E_OBJECT_CATEGORY_CONSTRUCTION_WALL:		CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[2]);	break;
    # case E_OBJECT_CATEGORY_CONSTRUCTION_ROAD:		CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[3]);	break;
    # case E_OBJECT_CATEGORY_LANDSCAPE_GAME:			CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[4]);	break;
    # case E_OBJECT_CATEGORY_LANDSCAPE_LIFE:			CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[5]);	break;
    # case E_OBJECT_CATEGORY_LANDSCAPE_SIGHT:			CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[6]);	break;
    # case E_OBJECT_CATEGORY_MATTER_TOOL:				CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[7]);	break;
    # case E_OBJECT_CATEGORY_MATTER_CARRY:			CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[8]);	break;
    # case E_OBJECT_CATEGORY_NATURE_TREE:				CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[9]);	break;
    # case E_OBJECT_CATEGORY_NATURE_GRASS:			CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[10]);	break;
    # case E_OBJECT_CATEGORY_NATURE_ROCK:				CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[11]);	break;
    # case E_OBJECT_CATEGORY_NATURE_ANIMAL:			CreateLeafNode(pPLObjProp->GetName(), m_hCat0TreeItem[12]);	break;
    # }
    # }

    m_TreeOrnament.Expand(m_hRoot, TVE_EXPAND)

    dGET_MAPOBJ_MODE() = eOEM_IDLE

    # object transform info.
    m_strTapMovementEdit.Format("%.2f", dGETHDL().m_fObjMovementSensitivity)
    m_strRotTabValue.Format("%.2f", dGETHDL().m_RotationTabValue)
    m_StrScaleValue.Format("%.2f", dGETHDL().m_ScalingValue)

    UpdateData(False)

def OnTvnSelchangedTree(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    hTreeItem = pNMTreeView.itemNew.hItem
    StrObjName = m_TreeOrnament.GetItemText(hTreeItem)

    Pos = [-999.0, -999.0, -999.0]
    PLEntityCreateParam: "SPLEntityCreateParam" = None
    PLEntityCreateParam.pPos = Pos

    if m_hRoot == hTreeItem:
        return

    if m_TreeOrnament.ItemHasChildren(hTreeItem):
        return

    #for(int i = 0; i < dNTL_ORNAMENT_OBJ_NUM; ++i)
    #	if(hTreeItem == m_hCat0TreeItem[i])
    #		return;

    # update display brush entity
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    dGET_BRUSH_ENTITY() = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, StrObjName.GetBuffer(0), PLEntityCreateParam))
    DBO_ASSERT(dGET_BRUSH_ENTITY(), "Entity create failed.")

    (CNtlPLObject(dGET_BRUSH_ENTITY())).SetFadeEnable(False)

    vDefP = [0.0, 0.0, 0.0]
    vDefS = [1.0, 1.0, 1.0]

    vDist: "RwV3d" = None
    vDist.x = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.x
    vDist.y = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.y
    vDist.z = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.z

    CNtlPLObject(dGET_BRUSH_ENTITY()).SetScale(vDefS)
    CNtlPLObject(dGET_BRUSH_ENTITY()).SetRotate(0.0, 0.0, 0.0)
    CNtlPLObject(dGET_BRUSH_ENTITY()).SetPosition(vDist)

    Name = [None] * 128  # was RwChar[128]
    strcpy_s(Name, 128, RwChar(CNtlPLObject(dGET_BRUSH_ENTITY()).GetName()))
    if (Name[3] == 'n' or Name[3] == 'N') and Name[4] == '_' and (Name[5] == 't' or Name[5] == 'T') and (Name[6] == 'r' or Name[6] == 'R') and (Name[7] == 'e' or Name[7] == 'E') and (Name[8] == 'e' or Name[8] == 'E') and Name[9] == '_':
        CNtlPLObject(dGET_BRUSH_ENTITY()).SetFlags(CNtlPLObject(dGET_BRUSH_ENTITY()).GetFlags() | NTL_PLEFLAG_SHADOW_PROP)

    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        CNtlPLObject(dGET_BRUSH_ENTITY()).SetLightMapObjectFlags(rtLTMAPOBJECTLIGHTMAP)
        CNtlPLObject(dGET_BRUSH_ENTITY()).SetLightMapMaterialFlags(rtLTMAPMATERIALLIGHTMAP)

        CNtlPLObject(dGET_BRUSH_ENTITY()).CheckLightmapFlags()

    dGET_CUR_PALETTE() = ePM_ORNAMENT
    dGET_MAPOBJ_MODE() = eOEM_PLACE

    if dGET_BRUSH_ENTITY():
        dGETHDL().m_pPreview.SetCameraAtObj(dGET_BRUSH_ENTITY())

    *pResult = 0

def OnActivate(self, nState, pWndOther, bMinimized) -> None:
    CDialog.OnActivate(nState, pWndOther, bMinimized)
def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def OnWindowPosChanging(self, lpwndpos) -> None:
    #
    # CRect wndRect, trayRect;
    #
    # int leftTaskbar = 0, rightTaskbar = 0, topTaskbar = 0, bottomTaskbar = 0;
    #
    # GetWindowRect(&wndRect);
    #
    # int m_nXOffset = 22;
    # int m_nYOffset = 22;
    #
    # // Screen resolution
    #
    # int screenWidth = GetSystemMetrics(SM_CXSCREEN);
    #
    # int screenHeight = GetSystemMetrics(SM_CYSCREEN);
    #
    #
    #
    # // Find the taskbar
    #
    # //CWnd* pWnd = FindWindow(_T("Shell_TrayWnd"), _T(""));
    # CWnd* pWnd = FindWindow(NULL, _T("SAVER 1.00"));
    #
    # if(!pWnd)
    # return;
    #
    # pWnd->GetWindowRect(&trayRect);
    #
    #
    #
    # int wndWidth = wndRect.right - wndRect.left;
    #
    # int wndHeight = wndRect.bottom - wndRect.top;
    #
    #
    #
    # if(trayRect.top <= 0 && trayRect.left <= 0 && trayRect.right >= screenWidth) {
    #
    # // top taskbar
    #
    # topTaskbar = trayRect.bottom - trayRect.top;
    #
    # }
    #
    # else if(trayRect.top > 0 && trayRect.left <= 0) {
    #
    # // bottom taskbar
    #
    # bottomTaskbar = trayRect.bottom - trayRect.top;
    #
    # }
    #
    # else if(trayRect.top <= 0 && trayRect.left > 0) {
    #
    # // right taskbar
    #
    # rightTaskbar = trayRect.right - trayRect.left;
    #
    # }
    #
    # else {
    #
    # // left taskbar
    #
    # leftTaskbar = trayRect.right - trayRect.left;
    #
    # }
    #
    #
    #
    # // Snap to screen border
    #
    # // Left border
    #
    # if(lpwndpos->x >= -m_nXOffset + leftTaskbar && lpwndpos->x <= leftTaskbar + m_nXOffset) {
    #
    # lpwndpos->x = leftTaskbar;
    #
    # }
    #
    #
    #
    # // Top border
    #
    # if(lpwndpos->y >= -m_nYOffset && lpwndpos->y <= topTaskbar + m_nYOffset) {
    #
    # lpwndpos->y = topTaskbar;
    #
    # }
    #
    #
    #
    # // Right border
    #
    # if(lpwndpos->x + wndWidth <= screenWidth - rightTaskbar + m_nXOffset &&  lpwndpos->x + wndWidth >= screenWidth - rightTaskbar - m_nXOffset) {
    #
    # lpwndpos->x = screenWidth - rightTaskbar - wndWidth;
    #
    # }
    #
    #
    #
    # // Bottom border
    #
    # if( lpwndpos->y + wndHeight <= screenHeight - bottomTaskbar + m_nYOffset  && lpwndpos->y + wndHeight >= screenHeight - bottomTaskbar - m_nYOffset) {
    #
    # lpwndpos->y = screenHeight - bottomTaskbar - wndHeight;
    #
    # }

    CDialog.OnWindowPosChanging(lpwndpos)

def UpdatePreview(self) -> "VOID":
    rt: "RECT" = None
    pt: "POINT" = None

    GetWindowRect(rt)
    GetCursorPos(pt)

    if pt.x > rt.left and pt.x < rt.right and pt.y > rt.top and pt.y < rt.bottom:
        if dGET_BRUSH_ENTITY():
            OldPos = dGET_BRUSH_ENTITY().GetPosition()

            CurPos = [0.0, 0.0, 0.0]
            dGET_BRUSH_ENTITY().SetPosition(CurPos)

            dGETHDL().m_pPreview.Update(dGET_BRUSH_ENTITY())

            dGET_BRUSH_ENTITY().SetPosition(OldPos)

def RenderPreview(self) -> "VOID":
    rt: "RECT" = None
    pt: "POINT" = None

    GetWindowRect(rt)
    GetCursorPos(pt)

    if pt.x > rt.left and pt.x < rt.right and pt.y > rt.top and pt.y < rt.bottom:
        if dGET_BRUSH_ENTITY():
            dGETHDL().m_pPreview.Render()

def RefreshScaleInfo(self, pEntity) -> "VOID":
    pScale = CNtlPLObject(pEntity).GetScale()

    m_CurDoodadScaleX.Format("%.2f", pScale.x)
    m_CurDoodadScaleY.Format("%.2f", pScale.y)
    m_CurDoodadScaleZ.Format("%.2f", pScale.z)

    UpdateData(False)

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
