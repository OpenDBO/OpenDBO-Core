# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EffectListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/EffectListCtrl.cpp` (1483 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EffectListCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from InputBox import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusDefine import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from EffectListCtrl import *  # noqa: F403 (it is fine)
from ..effectlistctrl import *  # noqa: F403 (it is fine)
from EventLayer import *  # noqa: F403 (it is fine)
from StringManager import *  # noqa: F403 (it is fine)
from EffectEditLayer import *  # noqa: F403 (it is fine)
from ..venuspropertycontainer import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)
from StringDialog import *  # noqa: F403 (it is fine)
from NtlResourceMeshSystem import *  # noqa: F403 (it is fine)


# CEffectListCtrl

#IMPLEMENT_DYNAMIC(CEffectListCtrl, CListCtrl)
def __init__(self):
    m_bSequence = True
    m_sItemNode.eNodeType = NODE_FOLDER
    m_pCopyResourceFolder = None
    m_bDrag = False
    m_bNotSelChange = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_CONTEXTMENU():
            def ON_COMMAND(arg0, arg1):
                def ON_COMMAND(arg0, arg1):
                    def ON_COMMAND(arg0, arg1):
                        def ON_NOTIFY_REFLECT(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_COMMAND(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_WM_TIMER():
                                                    def ON_NOTIFY_REFLECT(arg0, arg1):
                                                        def ON_COMMAND(arg0, arg1):
                                                            def ON_COMMAND(arg0, arg1):
                                                                def ON_COMMAND(arg0, arg1):
                                                                    def ON_COMMAND(arg0, arg1):
                                                                        def ON_WM_KEYDOWN():
                                                                            def ON_WM_KEYUP():
                                                                                def ON_NOTIFY_REFLECT(arg0, arg1):
                                                                                    def ON_COMMAND(arg0, OnCreateDecalSystem):
                                                                                        def ON_COMMAND(arg0, OnCreatePostEffectSystem):
                                                                                            def ON_COMMAND(arg0, OnCreateTraceEffectSystem):
                                                                                                def ON_COMMAND(arg0, OnCreateLineSystem):
                                                                                                    def ON_WM_LBUTTONUP():
                                                                                                        def ON_COMMAND(arg0, OnCreateFolder):
                                                                                                            def ON_COMMAND(arg0, OnDeleteFolder):
                                                                                                                def ON_COMMAND(arg0, OnRenameFolder):
                                                                                                                    #ON_NOTIFY_REFLECT(LVN_BEGINDRAG, &CEffectListCtrl::OnLvnBegindrag)
                                                                                                                    def ON_NOTIFY_REFLECT(arg0, OnNMReleasedcapture):
                                                                                                                        def END_MESSAGE_MAP():



                                                                                                                            # CEffectListCtrl 메시지 처리기입니다.


                                                                                                                            def OnCreate(self, lpCreateStruct) -> "int":
                                                                                                                                if CVenusGridCtrl.OnCreate(lpCreateStruct) == -1:
                                                                                                                                    return -1

                                                                                                                                # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                                                                                                                                if not m_image.Create(IDB_EFFECT_LIST_IMAGE,16,1,RGB(0, 255, 255)):
                                                                                                                                    return -1

                                                                                                                                SetImageList(m_image, LVSIL_SMALL)
                                                                                                                                pImageList = GetImageList(LVSIL_SMALL)
                                                                                                                                if pImageList:
                                                                                                                                    ImageList_GetIconSize(pImageList.m_hImageList, m_cxImage, m_cyImage)
                                                                                                                                else:
                                                                                                                                    return -1

                                                                                                                                return 0



def InitializeGrid(self) -> None:
    #
    # ExtendedStyle support:
    # LVS_EX_TRACKSELECT
    # LVS_EX_GRIDLINES
    # LVS_EX_FLATSB
    # LVS_EX_CHECKBOXES
    # LVS_EX_FLATSB
    # all other ExStyles are not supported...buhhh and you call your self a windows-developer :(
    SetExtendedStyle(LVS_EX_GRIDLINES|LVS_EX_CHECKBOXES); LPTSTR lpszCols[] = [_T("Name"),0]; LV_COLUMN lvColumn; lvColumn.mask = LVCF_FMT | LVCF_WIDTH | LVCF_TEXT | LVCF_SUBITEM; lvColumn.fmt = LVCFMT_LEFT; lvColumn.cx = 250; lvColumn.pszText = lpszCols[0]; InsertColumn(0, lvColumn); ] void CEffectListCtrl.OnContextMenu(CWnd* /*pWnd*/, CPoint point) [ CMenu menu; menu.CreatePopupMenu(); if(GetSelectedItem() == -1) [ menu.AppendMenu(MF_STRING, POPUP_CREATE_FOLDER, "Create &Folder"); menu.AppendMenu(MF_STRING, POPUP_EFFECT_SORT, "Effect Sort"); if (CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect != None and CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem == None) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, ID_EDIT_PASTE, "Paste\tCtrl+V(&P)"); ] menu.TrackPopupMenu(TPM_LEFTALIGN, point.x, point.y, self); return; ] CTreeItem* pSelectItem = GetTreeItem(GetSelectedItem()); ETreeItemLevel eLevel = GetTreeItemLevel(pSelectItem); switch(eLevel) [ case E_ITEM_LEVEL_FOLDER: [ menu.AppendMenu(MF_STRING, POPUP_CREATE_FOLDER, "Create &Folder"); menu.AppendMenu(MF_STRING, POPUP_CREATE_EFFECT, "Create &Effect"); menu.AppendMenu(MF_STRING, ID_EDIT_COPY, "Copy\tCtrl+C(&C)"); menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_RENAME_FOLDER, "&Rename Folder"); menu.AppendMenu(MF_STRING, POPUP_DELETE_FOLDER, "&Delete Folder"); ] break; case E_ITEM_LEVEL_EFFECT: [ menu.AppendMenu(MF_STRING, POPUP_TEST_EFFECT, "Create Instance Effect"); menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_CREATE_PARTICLE_SYSTEM, "&Particle"); menu.AppendMenu(MF_STRING, POPUP_CREATE_MESH_SYSTEM, "&Mesh"); menu.AppendMenu(MF_STRING, POPUP_CREATE_BEAM_SYSTEM, "&Beam"); menu.AppendMenu(MF_STRING, POPUP_CREATE_HURRICANE_SYSTEM, "&Hurricane"); menu.AppendMenu(MF_STRING, POPUP_CREATE_LIGHTNING_SYSTEM, "&Lightning"); menu.AppendMenu(MF_STRING, POPUP_CREATE_DECAL_SYSTEM, "&Decal"); menu.AppendMenu(MF_STRING, POPUP_CREATE_POST_EFFECT_SYSTEM, "&Post Effect"); menu.AppendMenu(MF_STRING, POPUP_CREATE_LINE_SYSTEM, "L&ine System"); menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, ID_EDIT_COPY, "Copy\tCtrl+C(&C)"); if (CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect != None and CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem != None) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, ID_EDIT_PASTE, "Paste\tCtrl+V(&P)"); ] menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_DELETE_EFFECT, "&Delete Effect"); ] break; case E_ITEM_LEVEL_SYSTEM: [ menu.AppendMenu(MF_STRING, ID_EDIT_CUT, "Cut\tCtrl+X(&T)"); menu.AppendMenu(MF_STRING, ID_EDIT_COPY, "Copy\tCtrl+C(&C)"); menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_DELETE_SYSTEM, "&Delete System"); ] break; default: NTL_ASSERTE(not "default"); ] menu.TrackPopupMenu(TPM_LEFTALIGN, point.x, point.y, self); ] RwInt32 CEffectListCtrl.GetImageIndexFromSystemType(RwInt32 nSystemType) [ switch(nSystemType) [ case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE: return IMAGE_INDEX_RESOURCE_PARTICLE; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_MESH: return IMAGE_INDEX_RESOURCE_MESH; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_BEAM: return IMAGE_INDEX_RESOURCE_BEAM; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_HURRICANE: return IMAGE_INDEX_RESOURCE_HURRICANE; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_LIGHTNING: return IMAGE_INDEX_RESOURCE_LIGHTNING; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_DECAL: return IMAGE_INDEX_RESOURCE_DECAL; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_POST_EFFECT: return IMAGE_INDEX_RESOURCE_POST_EFFECT; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_TRACE: return IMAGE_INDEX_RESOURCE_TRACE; case CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_LINE:
        pass  # TODO(snake): port the rest of this
    return IMAGE_INDEX_RESOURCE_LINE
    case _:
        NTL_ASSERTE(not "default")
    break
return -1

#------------------------------------------------------------------
#	FuncName	: RebuildResourceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildResourceEffect(self) -> None:
    #SetRedraw(1);

    if not CVenusPropertyContainer.GetInstance().m_svEffectProperty.empty():
        if not LoadXMLTree():
            AfxMessageBox("Xml File Not Found.\n Default Tree Create.")
            CreateDefaultXMLTree()
    else:
        DeleteAllItems()
        DeleteAll()
        m_sItemNode.vecChildList.clear()
        CNtlTreeXml.m_mapNode.clear()

#------------------------------------------------------------------
#	FuncName	: GetRootResourceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetRootResourceEffect(self) -> "CNtlResourceEffect":
    nItem = GetSelectedItem()
    if nItem == -1:
        return None

    pSelectItem = GetTreeItem(nItem)
    pRootItem = None
    if pSelectItem.m_lpNodeInfo.GetImage() == IMAGE_INDEX_RESOURCE_EFFECT:
        pRootItem = pSelectItem
    else:
        pRootItem = GetParentItem(pSelectItem)

    if pRootItem == None:
        return None

    pItemInfo = GetData(pRootItem)
    pResourceEffect = pItemInfo.m_lParam
    return pResourceEffect

#------------------------------------------------------------------
#	FuncName	: GetSelectResourceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetSelectResourceEffect(self) -> "CNtlResourceEffect":
    nItem = GetSelectedItem()
    if nItem == -1:
        return None

    pSelectItem = GetTreeItem(nItem)
    if pSelectItem == None:
        return None

    if pSelectItem.m_lpNodeInfo.GetImage() != IMAGE_INDEX_RESOURCE_EFFECT:
        return None

    pItem = GetData(pSelectItem)
    return pItem.m_lParam

#------------------------------------------------------------------
#	FuncName	: GetSelectResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetSelectResourceSystem(self) -> "CNtlResourceComponentSystem":
    nItem = GetSelectedItem()
    if nItem == -1:
        return None

    pSelectItem = GetTreeItem(nItem)
    if pSelectItem == None:
        return None

    if pSelectItem.m_lpNodeInfo.GetImage() == IMAGE_INDEX_RESOURCE_EFFECT or pSelectItem.m_lpNodeInfo.GetImage() == IMAGE_INDEX_RESOURCE_FOLDER:
        return None

    pItem = GetData(pSelectItem)
    return pItem.m_lParam

#------------------------------------------------------------------
#	FuncName	: GetSelectResourceData
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetSelectResourceData(self, pResourceEffect, pResourceSystem) -> None:
    pResourceEffect = None
    pResourceSystem = None

    nItem = GetSelectedItem()
    if nItem == -1:
        return

    pSelectItem = GetTreeItem(nItem)
    if pSelectItem == None:
        return

    pItem = GetData(pSelectItem)
    nSelectImage = pItem.GetImage()
    match nSelectImage:
        case IMAGE_INDEX_RESOURCE_EFFECT:
            pResourceEffect = GetSelectResourceEffect()
            NTL_ASSERTE(pResourceEffect)
        break
        case IMAGE_INDEX_RESOURCE_PARTICLE:
            case IMAGE_INDEX_RESOURCE_MESH:
                case IMAGE_INDEX_RESOURCE_BEAM:
                    case IMAGE_INDEX_RESOURCE_HURRICANE:
                        case IMAGE_INDEX_RESOURCE_LIGHTNING:
                            case IMAGE_INDEX_RESOURCE_DECAL:
                                case IMAGE_INDEX_RESOURCE_POST_EFFECT:
                                    case IMAGE_INDEX_RESOURCE_TRACE:
                                        case IMAGE_INDEX_RESOURCE_LINE:
                                            pResourceEffect = GetRootResourceEffect()
                                            NTL_ASSERTE(pResourceEffect)
                                            pResourceSystem = GetSelectResourceSystem()
                                            NTL_ASSERTE(pResourceSystem)
        break
        case IMAGE_INDEX_RESOURCE_FOLDER:
            break
        case _:
            NTL_ASSERTE(not "default")
        break

#------------------------------------------------------------------
#	FuncName	: CreateResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------

def CreateResourceSystem(self, nType, pSrcResourceSystem) -> None:
    selecteditem = GetSelectedItem()
    if selecteditem == -1:
        return

    pSelectItem = GetTreeItem(selecteditem)
    level = GetTreeItemLevel(pSelectItem)
    if level != E_ITEM_LEVEL_EFFECT:
        return

    pItem = GetData(pSelectItem)
    pResourceEffect = pItem.m_lParam

    strSystemName: "CString" = None
    count = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        match nType:
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_PARTICLE: strSystemName.Format("ParticleSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_MESH: strSystemName.Format("MeshSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_BEAM: strSystemName.Format("BeamSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_HURRICANE: strSystemName.Format("HurricaneSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_LIGHTNING: strSystemName.Format("LightningSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_DECAL: strSystemName.Format("DecalSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_POST_EFFECT: strSystemName.Format("PostEffectSystem%02d",count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_TRACE: strSystemName.Format("TraceEffectSystem%02d", count += 1)
                break
            case CNtlResourceComponentSystem::
                RESOURCE_SYSTEMTYPE_LINE: strSystemName.Format("LineSystem%02d", count += 1)
                break
            case _:
                NTL_ASSERTE(not "default")
                break
    if not (CVenusPropertyContainer.GetInstance().IsResourceSystem(pResourceEffect, strSystemName.GetBuffer(0))): break  # end of do-while

    pResourceSystem = CVenusPropertyContainer.GetInstance().CreateResourceSystem( pResourceEffect, nType, strSystemName.GetBuffer(0), pSrcResourceSystem)

    CVenusVisualManager.GetInstance().ResetInstanceEffect(pResourceEffect.GetName())

    nImageIndex = 0
    match nType:
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_PARTICLE
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_MESH
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_BEAM
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_HURRICANE
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_LIGHTNING
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_DECAL
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_POST_EFFECT
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_TRACE
            break
        case CNtlResourceComponentSystem::
            nImageIndex = IMAGE_INDEX_RESOURCE_LINE
            break
        case _:
            NTL_ASSERTE(not "default")
            break

    InsertTreeItem(strSystemName.GetBuffer(0), nImageIndex, pResourceSystem, pSelectItem)

    InvalidateRect(None, True)

def OnCreateEffect(self) -> None:
    pSelectItem = GetTreeItem(GetSelectedItem())
    pSelectNode = pSelectItem.m_lpNodeInfo.m_lParam
    CString strName, strSrcName
    count = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strName.Format("ResourceEffect%03d", count += 1)
    if not (CVenusPropertyContainer.GetInstance().GetProperty(PLENTITY_EFFECT, strName.GetBuffer(0))): break  # end of do-while

    pResourceEffect = CVenusPropertyContainer.GetInstance().CreateProperty(PLENTITY_EFFECT, strName.GetBuffer(0))
    NTL_ASSERTE(pResourceEffect != None)

    InsertTreeItem(strName, IMAGE_INDEX_RESOURCE_EFFECT, pResourceEffect, pSelectItem, LVIS_SELECTED | LVIS_FOCUSED)
    InvalidateRect(None, True)

    pNewNode = NTL_NEW SItemNode()
    pNewNode.eNodeType = NODE_SCIRPT
    pNewNode.strNodeName = strName
    pSelectNode.vecChildList.push_back(pNewNode)

    # Event layer 에서 사용하고 있는 이펙트의 리스트가 달라 지므로 갱신을 해 줘야 한다.
    pView = gGetEditLayer(EDIT_LAYER_EVENT)
    pView.ResetProperties()


def OnDeleteEffect(self) -> None:
    if AfxMessageBox("really ?", MB_OKCANCEL) != IDOK:
        return
    pResourceEffect = GetSelectResourceEffect()
    NTL_ASSERTE(pResourceEffect)

    pItem = GetTreeItem(GetSelectedItem())
    pParentItem = pItem.m_pParent
    pParentNode = pParentItem.m_lpNodeInfo.m_lParam
    pParentNode.EraseChildNode(pResourceEffect.GetName())

    CVenusVisualManager.GetInstance().DeleteInstanceEffect(pResourceEffect.GetName())

    if CVenusPropertyContainer.GetInstance().DeleteProperty(PLENTITY_EFFECT, pResourceEffect.GetName()):
        DeleteItemEx(GetTreeItem(GetSelectedItem()), GetSelectedItem())
    # Event layer 에서 사용하고 있는 이펙트의 리스가 달라 지므로 갱신을 해 줘야 한다.
    pView = gGetEditLayer(EDIT_LAYER_EVENT)
    pView.ResetProperties()

    InvalidateRect(None, True)


def OnCreateParticleSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE)

def OnCreateMeshSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_MESH)

def OnCreateBeamSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_BEAM)

def OnCreateHurricaneSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_HURRICANE)

def OnCreateLightningSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_LIGHTNING)

def OnCreateDecalSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_DECAL)

def OnCreatePostEffectSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_POST_EFFECT)

def OnCreateTraceEffectSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_TRACE)

def OnCreateLineSystem(self) -> None:
    CreateResourceSystem(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_LINE)


def OnDeleteSystem(self) -> None:
    if AfxMessageBox("really ?", MB_OKCANCEL) != IDOK:
        return
    pResourceEffect = GetRootResourceEffect()
    NTL_ASSERTE(pResourceEffect)

    pResourceSystem = GetSelectResourceSystem()
    NTL_ASSERTE(pResourceSystem)

    CVenusPropertyContainer.GetInstance().DeleteResourceSystem(pResourceEffect, pResourceSystem)

    CVenusVisualManager.GetInstance().ResetInstanceEffect(pResourceEffect.GetName())

    DeleteItemEx(GetTreeItem(GetSelectedItem()), GetSelectedItem())
    InvalidateRect(None, True)

def OnLvnItemchanged(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if pNMLV.uOldState == 0 and pNMLV.uNewState == 0:
        return  # No change

    *pResult = 0

    if m_bNotSelChange:
        return

    pResourceEffect = None
    pResourceSystem = None
    GetSelectResourceData(pResourceEffect, pResourceSystem)

    if CVenusVisualManager.GetInstance().m_pResourceEffect != pResourceEffect or CVenusVisualManager.GetInstance().m_pResourceSystem != pResourceSystem or CVenusVisualManager.GetInstance().m_nSystemDataFlag != 0:
        pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
        CVenusVisualManager.GetInstance().SetSelectResourceData(pResourceEffect, pResourceSystem, 0)
        pView.ResetProperties()
    nItem = GetSelectedItem()
    if nItem == -1:
        return

    pSelectItem = GetTreeItem(nItem)
    if pSelectItem == None:
        return

    pItem = GetData(pSelectItem)

    match pSelectItem.m_lpNodeInfo.GetImage():
        case IMAGE_INDEX_RESOURCE_FOLDER:  # 폴더
            if ItemHasChildren(pSelectItem):
                return

            BuildChildScript(pSelectItem)
        break
        case IMAGE_INDEX_RESOURCE_EFFECT:  # 이펙트
            pResourceEffect = pItem.m_lParam
            if pResourceEffect:
                pResourceEffect.m_bShow = GetCheck(nItem)

                # 만약 아직 자식 아이템들을 가지고 있지 않으면 생성해준다.
                if not ItemHasChildren(pSelectItem):
                    for each(CNtlResourceComponentSystem* pResourceSystem in pResourceEffect.m_svResourceSystem)
                        nImageIndex = GetImageIndexFromSystemType(pResourceSystem.GetSystemType())
                        BuildTreeItem(pResourceSystem.GetSystemName(), nImageIndex, pResourceSystem, pSelectItem, 0)
            else:
                MessageBox("Effect Property is Not Found")
        break
        case _:  # 그외는 시스템
            pResourceSystem = pItem.m_lParam
            pResourceSystem.m_bShow = GetCheck(nItem)
        break
def OnNMClick(self, pNMHDR, pResult) -> None:
    if CVenusVisualManager.GetInstance().m_nSystemDataFlag != 0:
        pResourceEffect = None
        pResourceSystem = None
        GetSelectResourceData(pResourceEffect, pResourceSystem)

        pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
        CVenusVisualManager.GetInstance().SetSelectResourceData(pResourceEffect, pResourceSystem, 0)
        pView.ResetProperties()

    # 부모 Node 체크시 하위 Node도 체크되게 만든다.
    SetAllChildCheck()

    *pResult = 0

def OnTestEffect(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    pResourceEffect = GetSelectResourceEffect()
    NTL_ASSERTE(pResourceEffect)

    # Popup menu 를 띄우고 있는시간이 있기 때문에 fElapsedTime 타임이 증가한다.
    # 그래서 이펙트의 시간차가 커서 이상한 모양으로 나오기 때문에 그 시간을 없애는 방향으로
    # timer 를 이용한다.
    m_strInstanceEffectName = pResourceEffect.GetName()
    SetTimer(0, 100, None)

def OnTimer(self, nIDEvent) -> None:
    KillTimer(0)

    match nIDEvent:
        case 0:
            pEffect = CVenusVisualManager.GetInstance().CreateEntity(PLENTITY_EFFECT, m_strInstanceEffectName.c_str())
        break
    CVenusGridCtrl.OnTimer(nIDEvent)


def OnEditCopy(self) -> None:
    pResourceEffect = None
    pResourceSystem = None
    GetSelectResourceData(pResourceEffect, pResourceSystem)

    eLevel = GetTreeItemLevel(GetTreeItem(GetSelectedItem()))

    if eLevel == E_ITEM_LEVEL_FOLDER:
        m_pCopyResourceFolder = GetTreeItem(GetSelectedItem())
        CVenusPropertyContainer.GetInstance().SetCopyResourceData(True, None, None, CVenusPropertyContainer.E_COPY_FOLDER)
    if eLevel == E_ITEM_LEVEL_EFFECT:
        CVenusPropertyContainer.GetInstance().SetCopyResourceData(True, pResourceEffect, pResourceSystem, CVenusPropertyContainer.E_COPY_EFFECT)
    elif eLevel == E_ITEM_LEVEL_SYSTEM:
        CVenusPropertyContainer.GetInstance().SetCopyResourceData(True, pResourceEffect, pResourceSystem, CVenusPropertyContainer.E_COPY_SYSTEM)

def OnEditCut(self) -> None:
    pResourceEffect = None
    pResourceSystem = None
    GetSelectResourceData(pResourceEffect, pResourceSystem)

    eLevel = GetTreeItemLevel(GetTreeItem(GetSelectedItem()))
    if eLevel == E_ITEM_LEVEL_FOLDER:
        m_pCopyResourceFolder = GetTreeItem(GetSelectedItem())
        CVenusPropertyContainer.GetInstance().SetCopyResourceData(False, None, None, CVenusPropertyContainer.E_COPY_FOLDER)
    else:
        CVenusPropertyContainer.GetInstance().SetCopyResourceData(False, pResourceEffect, pResourceSystem, 0)

def OnEditPaste(self) -> None:
    selecteditem = GetSelectedItem()
    pParentItem = None

    if selecteditem != -1:
        pParentItem = GetTreeItem(selecteditem)

    # 폴더의 카피 처리 구현
    if CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag == CVenusPropertyContainer.E_COPY_FOLDER:
        if GetTreeItemLevel(pParentItem) != E_ITEM_LEVEL_FOLDER:
            return

        pItemNode = m_pCopyResourceFolder.m_lpNodeInfo.m_lParam
        InsertItemRecursive(pItemNode, pParentItem, True)

        if not CVenusPropertyContainer.GetInstance().m_bCopyResourceData:  # Move
            DeleteItemRecursive(pItemNode)
            DeleteItemEx(m_pCopyResourceFolder, m_pCopyResourceFolder.m_nIndex)
            InvalidateRect(None, True)
    # 이펙트의 카피
    elif CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag == CVenusPropertyContainer.E_COPY_EFFECT:
        if GetTreeItemLevel(pParentItem) != E_ITEM_LEVEL_FOLDER:
            return

        CString strName, strSrcName
        count = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            strName.Format("ResourceEffect%03d", count += 1)
        if not (CVenusPropertyContainer.GetInstance().GetProperty(PLENTITY_EFFECT, strName)): break  # end of do-while

        pResourceEffect = CVenusPropertyContainer.GetInstance().CreateProperty(PLENTITY_EFFECT, strName, CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect)
        NTL_ASSERTE(pResourceEffect != None)

        InsertTreeItem(strName, IMAGE_INDEX_RESOURCE_EFFECT, pResourceEffect, pParentItem)

        # 하위 시스템들은 자동으로 카피된다.
        pView = gGetEditLayer(EDIT_LAYER_EVENT)
        pView.ResetProperties()

    # 하위 시스템의 카피
    elif CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag == CVenusPropertyContainer.E_COPY_SYSTEM:
        if selecteditem >= 0 and GetTreeItemLevel(GetTreeItem(selecteditem)) == E_ITEM_LEVEL_EFFECT:
            NTL_ASSERTE(CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem != None)
            NTL_ASSERTE(CVenusVisualManager.GetInstance().m_pResourceEffect != None)

            CreateResourceSystem(CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem.GetSystemType(), CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem)

            if not CVenusPropertyContainer.GetInstance().m_bCopyResourceData:
                # 밑 라인의 DeleteResourceSystem 에서 CVenusPropertyContainer::GetInstance().m_pCopyResourceEffect 가
                # 초기화가 되기 때문에 여기서 이름을 가지고 있다가 ResetInstanceEffect 할때 사용한다.
                strResourceEffectName = CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect.GetName()
                CVenusPropertyContainer.GetInstance().DeleteResourceSystem( CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect, CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem)

                CVenusVisualManager.GetInstance().ResetInstanceEffect(strResourceEffectName.c_str())

                #RebuildResourceEffect();

                CVenusPropertyContainer.GetInstance().SetCopyResourceData(True, None, None, 0)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    match nChar:
        case VK_INSERT:
            pResourceEffect = GetRootResourceEffect()
            if pResourceEffect != None:
                m_strInstanceEffectName = pResourceEffect.GetName()
                SetTimer(0, 100, None)
        break
        case VK_DELETE:
            nItem = GetSelectedItem()
            if nItem != -1:
                pSelectItem = GetTreeItem(nItem)
                if pSelectItem != None:
                    match GetTreeItemLevel(pSelectItem):
                        case E_ITEM_LEVEL_FOLDER:
                            OnDeleteFolder()
                        break
                        case E_ITEM_LEVEL_EFFECT:
                            OnDeleteEffect()
                        break
                        case E_ITEM_LEVEL_SYSTEM:
                            OnDeleteSystem()
                        break
        break
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break
        case 'C':
            if nFlags & MK_CONTROL:
                OnEditCopy()
        break
        case 'T':
            if nFlags & MK_CONTROL:
                OnEditCut()
        break
        case 'V':
            if nFlags & MK_CONTROL:
                if GetSelectedItem() == -1:
                    # 폴더만 메인 루트에 카피 가능
                    if CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag == CVenusPropertyContainer.E_COPY_FOLDER:
                        OnEditPaste()
                else:
                    pSelectItem = GetTreeItem(GetSelectedItem())
                    level = pSelectItem.m_lpNodeInfo.GetImage()
                    if level == IMAGE_INDEX_RESOURCE_FOLDER:
                        OnEditPaste()
                    elif level == IMAGE_INDEX_RESOURCE_EFFECT and CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect:
                        OnEditPaste()
                    elif CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem:
                        OnEditPaste()
        break
    CVenusGridCtrl.OnKeyDown(nChar, nRepCnt, nFlags)

def OnKeyUp(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match nChar:
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break

    CVenusGridCtrl.OnKeyUp(nChar, nRepCnt, nFlags)

def OnLvnColumnclick(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    # 이름을 클릭하면 폴더의 하위 이펙트들만 소트 된다.
    pParentItem = None
    pSelectItem = GetTreeItem(GetSelectedItem())
    if GetTreeItemLevel(pSelectItem) == E_ITEM_LEVEL_FOLDER:
        pParentItem = pSelectItem
    else:
        pParentItem = GetParentItem(pSelectItem)

    if not pParentItem or not ItemHasChildren(pParentItem):
        return

    m_bNotSelChange = True
    pos = GetHeadPosition(pParentItem)
    while pos:
        pChildItem = GetNextChild(pParentItem, pos)
        if pChildItem:
            DeleteItemEx(pChildItem, pChildItem.m_nIndex, False)

    pParentNode = pParentItem.m_lpNodeInfo.m_lParam
    pParentNode.SortChild()

    m_bNotSelChange = False

    uflag = LVIS_SELECTED | LVIS_FOCUSED
    SetItemState(pParentItem.m_nIndex, uflag, uflag)

    if not ItemHasChildren(pParentItem):
        BuildChildScript(pParentItem)

    #m_bSequence		= !m_bSequence;

    SetRedraw(1)
    InvalidateRect(None)
    UpdateWindow()

    *pResult = 0

def SetAllChildCheck(self) -> None:
    nIndex = GetSelectedItem()
    if nIndex < 0:
        return

    if GetCount() <= nIndex:
        return

    bCheck = GetCheck(nIndex)

    pSelectItem = GetTreeItem(nIndex)
    if pSelectItem == None:
        return

    if pSelectItem.m_lpNodeInfo.GetImage() != IMAGE_INDEX_RESOURCE_EFFECT:
        return

    # 확장되어 있지않으면 자식들을 체크하지 않는다.
    if IsCollapsed(pSelectItem):
        return

    if ItemHasChildren(pSelectItem):
        pos = GetHeadPosition(pSelectItem)
        while pos:
            pChildItem = GetNextChild(pSelectItem, pos)
            if pChildItem:
                if bCheck == False:
                    SetCheck(pChildItem.m_nIndex, False)
                else:
                    # Show가 적용된것만 Check 해준다.
                    pItemData = GetData(pChildItem)
                    pResourceComponent = pItemData.m_lParam
                    SetCheck(pChildItem.m_nIndex, pResourceComponent.m_bShow)


def OnLButtonUp(self, nFlags, point) -> None:
    # 드래그 & 드롭시에 아이템의 위치를 변경하여 준다.

    if m_bIsDragging:
        KillTimer(1)
        CImageList.DragLeave(self)
        CImageList.EndDrag()
        ReleaseCapture()
        m_bIsDragging = False
        SetItemState(m_nDragTarget, 0, LVIS_DROPHILITED)
        if (m_nDragTarget != -1) and (m_nDragTarget != m_nDragItem) and (m_nDragItem != -1):
            pSource = GetTreeItem(m_nDragItem)
            pTarget = GetTreeItem(m_nDragTarget)
            pSourceParent = pSource.m_pParent

            if GetTreeItemLevel(pTarget) == E_ITEM_LEVEL_FOLDER:
                if GetTreeItemLevel(pSource) == E_ITEM_LEVEL_FOLDER:
                    pItemNode = pSource.m_lpNodeInfo.m_lParam
                    pTargetNode = pTarget.m_lpNodeInfo.m_lParam

                    if pItemNode.IsChildNode(pTargetNode):
                        AfxMessageBox("Not Allow Move [Parent Folder] -> [Child Folder]")
                        CListCtrl.OnLButtonUp(nFlags, point)
                        return

                    if pSourceParent:
                        pParentItemNode = pSourceParent.m_lpNodeInfo.m_lParam
                        pParentItemNode.EraseChildNode(pItemNode)
                    else:
                        m_sItemNode.EraseChildNode(pItemNode)

                    pTargetNode.vecChildList.push_back(pItemNode)

                    DeleteItemEx(pSource, m_nDragItem)

                    # NOTE: 자식을 안가지고 있는 경우에는 ItemChange에서 검색해서 자식을 추가하기 때문에
                    # 여기서는 추가하지 않아야 한다.
                    if ItemHasChildren(pTarget):
                        InsertItemRecursive(pItemNode, pTarget, True)

                    InvalidateRect(None, True)
                elif GetTreeItemLevel(pSource) == E_ITEM_LEVEL_EFFECT:
                    pSourceEffect = pSource.m_lpNodeInfo.m_lParam
                    strName = pSourceEffect.GetName()

                    pParentNode = pSourceParent.m_lpNodeInfo.m_lParam
                    pTargetNode = pTarget.m_lpNodeInfo.m_lParam
                    pItemNode = pParentNode.EraseChildNode(strName)
                    pTargetNode.vecChildList.push_back(pItemNode)

                    if ItemHasChildren(pTarget):
                        InsertTreeItem(strName, IMAGE_INDEX_RESOURCE_EFFECT, pSourceEffect, pTarget)

                    DeleteItemEx(pSource, m_nDragItem)

                    InvalidateRect(None, True)
    else:
        CListCtrl.OnLButtonUp(nFlags, point)

def LoadXMLTree(self) -> "RwBool":
    if CVenusConfig.GetInstance().m_strFileName.GetLength() == 0:
        return False

    USES_CONVERSION
    xmlLoad: "CNtlTreeXml" = None
    strXmlFilePath = PATH_TREE_XML
    strXmlFilePath += CVenusConfig.GetInstance().m_strFileName
    strXmlFilePath.Replace(".eff", ".xml")

    if not xmlLoad.LoadTreeXML(A2W(strXmlFilePath), m_sItemNode):
        szMsg = [0,]
        sprintf(szMsg, "[%s] Is Load Error!", strXmlFilePath)
        AfxMessageBox(szMsg)
        return False

    DeleteAllItems()
    DeleteAll()
    InsertItemRecursive(m_sItemNode, None, False)

    return True

def InsertItemRecursive(self, pItemNode, pParentItem, bUpdate) -> None:
    if pItemNode.eNodeType == NODE_SCIRPT:
        pass  # TODO(snake): port the rest of this
        # 스크립트라면 자신을 추가하고 끝낸다.
        #InsertTreeItem(pItemNode->strNodeName, IMAGE_INDEX_RESOURCE_EFFECT, NULL, pParentItem);
    else:  # 폴더라면 자식들을 재귀로 돈다.
        pItem = None
        if pItemNode != m_sItemNode:  # 메인 루트 폴더는 제외한다.
            pItem = BuildTreeItem(pItemNode.strNodeName, IMAGE_INDEX_RESOURCE_FOLDER, pItemNode, pParentItem, bUpdate)

        #for each(SItemNode* pChildNode in pItemNode->vecChildList)
        #{
        #    if(pChildNode)
        #    {
        #        InsertItemRecursive(pChildNode, pItem, bUpdate);
        #    }
        #}

        for each(SItemNode* pChildNode in pItemNode.vecChildList)
            if pChildNode.eNodeType == NODE_FOLDER:
                BuildTreeItem(pChildNode.strNodeName, IMAGE_INDEX_RESOURCE_FOLDER, pChildNode, pItem, bUpdate)


def GetTreeItemLevel(self, pItem) -> "ETreeItemLevel":
    if pItem == None:
        return E_ITEM_LEVEL_INVALID

    level: "ETreeItemLevel" = None
    nImage = pItem.m_lpNodeInfo.GetImage()
    if nImage == IMAGE_INDEX_RESOURCE_EFFECT:
        level = E_ITEM_LEVEL_EFFECT
    elif nImage == IMAGE_INDEX_RESOURCE_FOLDER:
        level = E_ITEM_LEVEL_FOLDER
    elif nImage < IMAGE_INDEX_RESOURCE_MAX_COUNT:
        level = E_ITEM_LEVEL_SYSTEM
    else:
        level = E_ITEM_LEVEL_INVALID

    return level

# 새로운 폴더를 생성한다.
def OnCreateFolder(self) -> None:
    strNewFolderName: "str" = None
    static CInputBox cInputBox(AfxGetInstanceHandle())
    szNewName = [0,]
    if not cInputBox.ShowInputBox(None, "New Folder", "Input Create Folder Name", szNewName, 20):
        return

    if strlen(szNewName) == 0:
        return

    strNewFolderName = szNewName

    nSelectItem = GetSelectedItem()
    if nSelectItem != -1:
        pParentItem = GetTreeItem(nSelectItem)
        if not pParentItem or GetTreeItemLevel(pParentItem) != E_ITEM_LEVEL_FOLDER:
            return

        pParentItemNode = pParentItem.m_lpNodeInfo.m_lParam
        pNewItemNode = NTL_NEW SItemNode()
        pParentItemNode.vecChildList.push_back(pNewItemNode)
        pNewItemNode.strNodeName = szNewName
        pNewItemNode.eNodeType = NODE_FOLDER
        InsertTreeItem(pNewItemNode.strNodeName, IMAGE_INDEX_RESOURCE_FOLDER, pNewItemNode, pParentItem)
    else:
        pNewItemNode = NTL_NEW SItemNode()
        m_sItemNode.vecChildList.push_back(pNewItemNode)
        pNewItemNode.strNodeName = szNewName
        pNewItemNode.eNodeType = NODE_FOLDER
        BuildTreeItem(pNewItemNode.strNodeName, IMAGE_INDEX_RESOURCE_FOLDER, pNewItemNode, None)

# 폴더를 삭제한다.
def OnDeleteFolder(self) -> None:
    if AfxMessageBox("really Delete Folder?", MB_OKCANCEL) != IDOK:
        return

    pSelectItem = GetTreeItem(GetSelectedItem())
    pItemNode = pSelectItem.m_lpNodeInfo.m_lParam

    DeleteItemRecursive(pItemNode)

    DeleteItemEx(GetTreeItem(GetSelectedItem()), GetSelectedItem())

    InvalidateRect(None, True)

def DeleteItemRecursive(self, pItemNode) -> None:
    if pItemNode.eNodeType == NODE_FOLDER:
        pItemNode.eNodeType = NODE_NONE
        for each(SItemNode* pChildNode in pItemNode.vecChildList)
            DeleteItemRecursive(pChildNode)

        pItemNode.vecChildList.clear()
    elif pItemNode.eNodeType == NODE_SCIRPT:
        CVenusVisualManager.GetInstance().DeleteInstanceEffect(pItemNode.strNodeName)
        CVenusPropertyContainer.GetInstance().DeleteProperty(PLENTITY_EFFECT, pItemNode.strNodeName)

# 폴더의 이름을 변경한다.
def OnRenameFolder(self) -> None:
    pSelectItem = GetTreeItem(GetSelectedItem())
    if not pSelectItem:
        return

    static CInputBox cInputBox(AfxGetInstanceHandle())
    szNewName = [0,]
    if cInputBox.ShowInputBox(None, "Rename Folder", "Input New Folder Name", szNewName, 20):
        if strlen(szNewName) > 0:
            pItemNode = pSelectItem.m_lpNodeInfo.m_lParam
            pItemNode.strNodeName = szNewName
            ResetTreeItemName(szNewName)

def OnLvnBegindrag(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)
    m_bDrag = True
    *pResult = 0

def OnNMReleasedcapture(self, pNMHDR, pResult) -> None:
    if m_bDrag:
        a = 0
        m_bDrag = False

    *pResult = 0

def SaveXMLTree(self, szFileName) -> "RwBool":
    if not szFileName:
        return False

    USES_CONVERSION

    strRootName = "Effect Script"
    xmlSave: "CNtlTreeXml" = None
    xmlSave.CreateXML(A2W(strRootName))

    nIndex = GetNextItem(-1, LVNI_ALL)
    if nIndex != -1:
        pos = GetRootHeadPosition()
        while pos != None:
            pParentItem = GetNextRoot(pos)
            pItem = pParentItem

            if not ItemHasChildren(pParentItem):
                BuildChildScript(pParentItem)

            xmlSave.AddFolderNode(None, A2W(pItem.m_lpNodeInfo.GetItemText()))

            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                pCur = GetNext(pParentItem, pItem, True, False)

                if not IsChildOf(pParentItem, pCur):
                    break
                if pCur == pItem:
                    break
                if GetTreeItemLevel(pCur) == E_ITEM_LEVEL_SYSTEM:  # 시스템은 저장안한다.
                    pItem = pCur
                    continue

                CString strParentName, strCurName
                if pParentItem:
                    strParentName = pParentItem.m_lpNodeInfo.GetItemText()
                else:
                    strParentName = strRootName
                strCurName = pCur.m_lpNodeInfo.GetItemText()

                match GetTreeItemLevel(pCur):
                    case E_ITEM_LEVEL_FOLDER:
                        pItemNode = pCur.m_lpNodeInfo.m_lParam
                        if pItemNode.eNodeType == NODE_NONE:
                            pass  # TODO(snake): port the rest of this

                        else:
                            xmlSave.AddFolderNode(A2W(strParentName), A2W(strCurName))
                    break
                    case E_ITEM_LEVEL_EFFECT:
                        xmlSave.AddScriptNode(A2W(strParentName), A2W(strCurName))
                    break

                pItem = pCur

    return xmlSave.Save(A2W(szFileName))

def BuildChildScript(self, pParentItem) -> None:
    pItemNode = pParentItem.m_lpNodeInfo.m_lParam
    if pItemNode:
        for each(SItemNode* pChildNode in pItemNode.vecChildList)
            if pChildNode.eNodeType == NODE_SCIRPT:  # 하위 스크립트(이펙트)들을 추가한다.
                pResourceEffect = CVenusPropertyContainer.GetInstance().FindProperty(pChildNode.strNodeName)
                # 중복된 이름의 이펙트가 이미 존재하면 새로 추가하지 않는다.
                if pResourceEffect:
                    BuildTreeItem(pChildNode.strNodeName, IMAGE_INDEX_RESOURCE_EFFECT, pResourceEffect, pParentItem)
            elif pChildNode.eNodeType == NODE_FOLDER:
                BuildTreeItem(pChildNode.strNodeName, IMAGE_INDEX_RESOURCE_FOLDER, pChildNode, pParentItem)

def CreateDefaultXMLTree(self) -> None:
    #m_sItemNode.vecChildList.clear();
    pRootItem = None
    pRootNode = None

    # 루트 노드 생성
    strRootNodeName = "NewTree"
    pRootItem = Search(strRootNodeName, None)
    if not pRootItem or GetTreeItemLevel(pRootItem) != E_ITEM_LEVEL_FOLDER:  # 동일 이름의 폴더가 존재하지 않음.
        pRootNode = NTL_NEW SItemNode()
        pRootNode.eNodeType = NODE_FOLDER
        pRootNode.strNodeName = strRootNodeName
        m_sItemNode.vecChildList.push_back(pRootNode)
        pRootItem = BuildTreeItem(strRootNodeName, IMAGE_INDEX_RESOURCE_FOLDER, pRootNode, None)
    else:  # 동일 이름의 폴더가 존재함 (Merge)
        pRootNode = pRootItem.m_lpNodeInfo.m_lParam

    # 이펙트별 노드 생성
    for each(CNtlResourceEffect* pResourceEffect in CVenusPropertyContainer.GetInstance().m_svEffectProperty)
        # 이미 동일한 노드가 있는 경우는 새로 추가하지 않는다.
        if CNtlTreeXml.m_mapNode.find(pResourceEffect.GetName()) != CNtlTreeXml.m_mapNode.end():
            continue

        pItemNode = NTL_NEW SItemNode()
        pItemNode.eNodeType = NODE_SCIRPT
        pItemNode.strNodeName = pResourceEffect.GetName()
        pRootNode.vecChildList.push_back(pItemNode)

        BuildTreeItem(pResourceEffect.GetName(), IMAGE_INDEX_RESOURCE_EFFECT, pResourceEffect, pRootItem)

        CNtlTreeXml.m_mapNode[pResourceEffect.GetName()] = pItemNode

def ResetTreeItemName(self, strName) -> None:
    # 이펙트 아이템은 SData를 안가지고 있다.
    pSelectItem = GetTreeItem(GetSelectedItem())
    if GetTreeItemLevel(pSelectItem) != E_ITEM_LEVEL_SYSTEM:  # System은 Node에 포함되지 않기때문에 추가 작업이 없다.
        pParentItem = pSelectItem.m_pParent

        pChildNode = None
        if pParentItem:
            pParentNode = pParentItem.m_lpNodeInfo.m_lParam
            for each(SItemNode* pNode in pParentNode.vecChildList)
                if pNode.strNodeName == pSelectItem.m_lpNodeInfo.GetItemText():
                    pChildNode = pNode
                    break
        else:
            pChildNode = m_sItemNode.GetChildNode(pSelectItem.m_lpNodeInfo.GetItemText())

        if pChildNode:
            pChildNode.strNodeName = strName

    CVenusGridCtrl.ResetTreeItemName(strName)

def DeleteItemEx(self, pSelItem, nItem, bUpdate=True*/) -> None:
    if CNtlTreeXml.m_mapNode.find(pSelItem.m_lpNodeInfo.GetItemText()) != CNtlTreeXml.m_mapNode.end():
        CNtlTreeXml.m_mapNode.erase(CNtlTreeXml.m_mapNode.find(pSelItem.m_lpNodeInfo.GetItemText()))

    __super.DeleteItemEx(pSelItem, nItem, bUpdate)
