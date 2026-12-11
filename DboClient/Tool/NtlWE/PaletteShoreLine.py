# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteShoreLine.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteShoreLine.cpp` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteShoreLine.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteShoreLine import *  # noqa: F403 (it is fine)
from NtlPLShoreLine import *  # noqa: F403 (it is fine)
from NtlPLShoreLineProp import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)


# CPaletteShoreLine 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteShoreLine::IDD, pParent)
        m_hSelect = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SCRIPT_TREE, m_TreeCtrl)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #ON_BN_CLICKED(IDC_AUTO_GEN_SHORELINE, &CPaletteShoreLine::OnBnClickedAutoGenShoreline)
    def ON_NOTIFY(arg0, arg1, OnTvnSelchangedScriptTree):
        def END_MESSAGE_MAP():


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

def InitializeWorldData(self) -> None:
    if not dGETAPP().GetNtlPLWorldEntity() or not dGETAPP().GetNtlPLWorldEntity().GetWorldReady():
        return

    m_TreeCtrl.DeleteAllItems()

    m_hSelect = None

    TI: "TVINSERTSTRUCT" = None
    pProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))

    # create root nodes
    if pProp.m_vecUVSingleSLC.size():
        TI.hParent = TVI_ROOT
        TI.hInsertAfter = TVI_LAST
        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        TI.item.iImage = 0
        TI.item.iSelectedImage = 1
        TI.item.pszText = "UV Single"
        m_hRoot[0] = m_TreeCtrl.InsertItem(TI)

    if pProp.m_vecUVDualSLC.size():
        TI.hParent = TVI_ROOT
        TI.hInsertAfter = TVI_LAST
        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        TI.item.iImage = 0
        TI.item.iSelectedImage = 1
        TI.item.pszText = "UV Dual"
        m_hRoot[1] = m_TreeCtrl.InsertItem(TI)

    if pProp.m_vecSequenceSLC.size():
        TI.hParent = TVI_ROOT
        TI.hInsertAfter = TVI_LAST
        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        TI.item.iImage = 0
        TI.item.iSelectedImage = 1
        TI.item.pszText = "Sequence"
        m_hRoot[2] = m_TreeCtrl.InsertItem(TI)

    # create leaf nodes
    for i in range(0, pProp.m_vecUVSingleSLC.size()):
        pUVSingleSLC = pProp.m_vecUVSingleSLC[i]

        TI.hParent = m_hRoot[0]
        TI.hInsertAfter = TVI_LAST
        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        TI.item.iImage = 0
        TI.item.iSelectedImage = 1
        TI.item.pszText = pUVSingleSLC.m_KeyName
        m_TreeCtrl.InsertItem(TI)

    for i in range(0, pProp.m_vecUVDualSLC.size()):
        pUVDualSLC = pProp.m_vecUVDualSLC[i]

        TI.hParent = m_hRoot[1]
        TI.hInsertAfter = TVI_LAST
        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        TI.item.iImage = 0
        TI.item.iSelectedImage = 1
        TI.item.pszText = pUVDualSLC.m_KeyName
        m_TreeCtrl.InsertItem(TI)

    for i in range(0, pProp.m_vecSequenceSLC.size()):
        pSequenceSLC = pProp.m_vecSequenceSLC[i]

        TI.hParent = m_hRoot[2]
        TI.hInsertAfter = TVI_LAST
        TI.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        TI.item.iImage = 0
        TI.item.iSelectedImage = 1
        TI.item.pszText = pSequenceSLC.m_KeyName
        m_TreeCtrl.InsertItem(TI)

    UpdateData(False)

# CPaletteShoreLine 메시지 처리기입니다.
#
# void CPaletteShoreLine::OnBnClickedAutoGenShoreline()
# {
# // TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
# }
def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnTvnSelchangedScriptTree(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    m_hSelect = pNMTreeView.itemNew.hItem
    StrObjName = m_TreeCtrl.GetItemText(m_hSelect)

    if m_hRoot[0] == m_hSelect or m_hRoot[1] == m_hSelect or m_hRoot[2] == m_hSelect:
        return

    if m_TreeCtrl.ItemHasChildren(m_hSelect):
        return

    hParentItem = m_TreeCtrl.GetParentItem(m_hSelect)
    StrObjPName = m_TreeCtrl.GetItemText(hParentItem)
    pProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))
    strName = StrObjName.GetBuffer(0)

    if not StrObjPName.Compare("UV Single"):
        pProp.SetCurProp(eST_UV_SINGLE, strName)
    elif not StrObjPName.Compare("UV Dual"):
        pProp.SetCurProp(eST_UV_DUAL, strName)
    elif not StrObjPName.Compare("Sequence"):
        pProp.SetCurProp(eST_SEQUENCE, strName)

    *pResult = 0

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def Reset(self) -> "VOID":
    strDummy: "string" = None
    CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE)).SetCurProp(eST_NOTHING, strDummy)
