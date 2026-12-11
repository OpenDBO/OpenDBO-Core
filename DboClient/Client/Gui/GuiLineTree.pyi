# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuiLineTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GuiLineTree.h` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: GuiLineTree.h
# Desc: GuiLineTree - QuestList, Quest Window등에서 사용될 모듈.
#		 트리구조와 LineID만 관할하며, 좌표와 렌더링, 인터랙티브는 상속하여 구현
#
# 2006.10.16 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_LINE_TREE_H__  (preprocessor? i barely know her)
__GUI_LINE_TREE_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)

CGuiLineTree = object  # forward declaration (python: "what is a forward declaration")

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CGuiLineTreeNode:
    # public:  (we are all consenting adults here)
    #! Typedef
    LIST_LINENODE = list

    def __init__(self, pMgr, nID): ...
    def __del__(self, arg1): ...

    #! Attribute
    def GetParentNode(self, arg1) -> "CGuiLineTreeNode": ...
    def GetID(self, arg1) -> "RwInt32": ...
    def GetPosX(self, arg1) -> "RwInt32": ...
    def IsExpand(self, arg1) -> "RwBool": ...
    def IsRootNode(self, arg1) -> "RwBool": ...
    def IsChildExist(self, arg1) -> "RwBool": ...
    def IsVisible(self, arg1) -> "RwBool": ...

    def SetParentNode(self, pParentNode) -> "VOID": ...
    def SetID(self, nID) -> "VOID": ...
    def SetPosX(self, nPosX) -> "VOID": ...

    #! Operation
    def AddChildNode(self, pNode) -> "VOID": ...
    def DeleteChildNode(self, nID) -> "VOID": ...
    def ClearChildNodes(self, arg1) -> "VOID": ...

    def FindChildNode(self, nID) -> "CGuiLineTreeNode": ...
    def GetChildNodeAll(self, arg1) -> "LIST_LINENODE":
        return &m_listpChild

    def RecursiveSetLineID(self, nLineID) -> "RwInt32": ...
    def RecursiveChildHide(self, arg1) -> "VOID": ...

    #! Virtual
    def Expand(self, bExpand) -> "VOID": ...
    def ExpandChild(self, bExpand) -> "VOID": ...
    def ShowProc(self, arg1) -> "VOID": ...  # 포함 컴포넌트의 Show, 좌표지정등을 오버라이드.
    def HideProc(self, arg1) -> "VOID": ...  # 포함 컴포넌트의 Hide등으로 오버라이드.

    # protected:  (we are all consenting adults here)
    self.m_pMgr: "CGuiLineTree" = None
    self.m_pParent: "CGuiLineTreeNode" = None
    self.m_listpChild: "LIST_LINENODE" = None
    self.m_nID: "RwInt32" = None  # 고유 ID
    self.m_nLineID: "RwInt32" = None  # 라인 ID
    self.m_nPosX: "RwInt32" = None  # 시작점
    self.m_nPosY: "RwInt32" = None
    self.m_bIsExpand: "RwBool" = None
    self.m_bShow: "RwBool" = None  # 이 노드가 보이는 노드인가.

def GetParentNode(self, arg1) -> "CGuiLineTreeNode":
    return m_pParent

def GetID(self, arg1) -> "RwInt32":
    return m_nID

def GetPosX(self, arg1) -> "RwInt32":
    return m_nPosX

def IsExpand(self, arg1) -> "RwBool":
    return m_bIsExpand

def IsRootNode(self, arg1) -> "RwBool":
    return ( m_pParent ) ? False : True

def IsChildExist(self, arg1) -> "RwBool":
    return ( m_listpChild.empty() ) ? False : True

def IsVisible(self, arg1) -> "RwBool":
    return m_bShow

def SetParentNode(self, pParentNode) -> "VOID":
    m_pParent = pParentNode

def SetID(self, nID) -> "VOID":
    m_nID = nID

def SetPosX(self, nPosX) -> "VOID":
    m_nPosX = nPosX

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
GUILINETREE_ROOTNODE_ID = -1
GUILINETREE_DEFAULT_HEIGHT = 20
GUILINETREE_DEFAULT_MARGIN = 3
GUILINETREE_DEFAULT_CHILDMARGINX = 10
GUILINETREE_DEFAULT_SCROLLBARWIDTH = 16

class CGuiLineTree:
    # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, rect, pParent, nLineHeight=GUILINETREE_DEFAULT_HEIGHT, nLineMargin=GUILINETREE_DEFAULT_MARGIN, nChildXMargin=GUILINETREE_DEFAULT_CHILDMARGINX, nScrollBarWidth=GUILINETREE_DEFAULT_SCROLLBARWIDTH) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def AddNode(self, pNode, nParentID=GUILINETREE_ROOTNODE_ID) -> "VOID": ...  # Add, Delete시 적용기준이 있다면 Override 혹은 Overload 해야함.
    def DeleteNode(self, nID) -> "VOID": ...
    def ClearNodes(self, arg1) -> "VOID": ...  # 루트노드는 지우지 않음.

    def FindNode(self, nID) -> "CGuiLineTreeNode": ...
    def RecalcLineID(self, arg1) -> "VOID": ...

    #! Attribute
    def GetRootNode(self, arg1) -> "CGuiLineTreeNode": ...
    def GetMaxLine(self, arg1) -> "RwInt32": ...
    def GetLineHeight(self, arg1) -> "RwInt32": ...
    def GetLineMargin(self, arg1) -> "RwInt32": ...
    def GetScrollOffset(self, arg1) -> "RwInt32": ...
    def GetChildXMargin(self, arg1) -> "RwInt32": ...
    def GetParentGui(self, arg1) -> "gui.CComponent": ...
    def GetScrollBar(self, arg1) -> "gui.CScrollBar": ...

    # protected:  (we are all consenting adults here)
    # CallBack
    def OnScrollChanged(self, nNewOffset) -> "VOID": ...

    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None

    # Variable
    self.m_nLineHeight: "RwInt32" = None  # 라인폭.
    self.m_nLineMargin: "RwInt32" = None  # 라인간 여백.
    self.m_nScrollOffset: "RwInt32" = None  # 스크롤 옵셋.
    self.m_nMaxLine: "RwInt32" = None  # 최대 라인수.
    self.m_nChildXMargin: "RwInt32" = None  # child node의 들여쓰기 값.
    self.m_pScroll: "gui.CScrollBar" = None  # 스크롤 바
    self.m_pLineTree: "gui.CDialog" = None  # Line Tree Dialog

    self.m_pRootNode: "CGuiLineTreeNode" = None

def GetRootNode(self, arg1) -> "CGuiLineTreeNode":
    return m_pRootNode

def GetMaxLine(self, arg1) -> "RwInt32":
    return m_nMaxLine

def GetLineHeight(self, arg1) -> "RwInt32":
    return m_nLineHeight

def GetLineMargin(self, arg1) -> "RwInt32":
    return m_nLineMargin

def GetScrollOffset(self, arg1) -> "RwInt32":
    return m_nScrollOffset

def GetChildXMargin(self, arg1) -> "RwInt32":
    return m_nChildXMargin

def GetParentGui(self, arg1) -> "gui.CComponent":
    return m_pLineTree

def GetScrollBar(self, arg1) -> "gui.CScrollBar":
    return m_pScroll

# #endif//__GUI_LINE_TREE_H__
