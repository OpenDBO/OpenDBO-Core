# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuiLineTree.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GuiLineTree.cpp` (302 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GuiLineTree import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CGuiLineTreeNode
def __init__(self, pMgr, nID):
    super().__init__()  # was a C++ initializer list: m_pMgr( pMgr ), m_pParent( NULL ), m_nID( nID ), m_nLineID( 0 ), m_bIsExpand( FALSE ), m_nPosX( 0 ), m_nPosY( 0 ), m_bShow( FALSE )


def __del__(self, arg1):
    ClearChildNodes()

def AddChildNode(self, pNode) -> "VOID":
    if not pNode:
        return

    m_listpChild.push_back( pNode )

    pNode.SetParentNode( self )
    pNode.SetPosX( m_nPosX + m_pMgr.GetChildXMargin() )

    m_pMgr.RecalcLineID()

def DeleteChildNode(self, nID) -> "VOID":
    it: "LIST_LINENODE.iterator" = None

    for it in range(m_listpChild.begin(), m_listpChild.end()):
        pNode = (*it)

        if pNode.GetID() == nID:
            NTL_DELETE( pNode )
            m_listpChild.erase( it )

            m_pMgr.RecalcLineID()

            break

def ClearChildNodes(self, arg1) -> "VOID":
    it: "LIST_LINENODE.iterator" = None

    for it in range(m_listpChild.begin(), m_listpChild.end()):
        pChildNode = (*it)

        NTL_DELETE( pChildNode )

    m_listpChild.clear()

def FindChildNode(self, nID) -> "CGuiLineTreeNode":
    it: "LIST_LINENODE.iterator" = None

    for it in range(m_listpChild.begin(), m_listpChild.end()):
        pNode = (*it)

        if pNode.GetID() == nID:
            return pNode
        else:
            pNode2 = pNode.FindChildNode( nID )
            if pNode2:
                return pNode2

    return None

def RecursiveSetLineID(self, nLineID) -> "RwInt32":
    m_nLineID = nLineID += 1

    if m_nLineID > 0 and m_nLineID <= m_pMgr.GetMaxLine():
        self.ShowProc()
    else:
        self.HideProc()

    if IsExpand():
        it: "LIST_LINENODE.iterator" = None

        for it in range(m_listpChild.begin(), m_listpChild.end()):
            pNode = (*it)

            nLineID = pNode.RecursiveSetLineID( nLineID )
    else:
        RecursiveChildHide()

    # Return Value : 다음 행의 LineID
    return nLineID

def RecursiveChildHide(self, arg1) -> "VOID":
    it: "LIST_LINENODE.iterator" = None

    for it in range(m_listpChild.begin(), m_listpChild.end()):
        pNode = (*it)

        pNode.RecursiveChildHide()
        pNode.HideProc()

def ShowProc(self, arg1) -> "VOID":
    m_bShow = True
    m_nPosY = ( m_nLineID - 1 ) * ( m_pMgr.GetLineMargin() + m_pMgr.GetLineHeight() )

def HideProc(self, arg1) -> "VOID":
    m_bShow = False

def Expand(self, bExpand) -> "VOID":
    m_bIsExpand = bExpand
    m_pMgr.RecalcLineID()

def ExpandChild(self, bExpand) -> "VOID":
    it: "LIST_LINENODE.iterator" = None

    for it in range(m_listpChild.begin(), m_listpChild.end()):
        pNode = (*it)

        pNode.Expand( bExpand )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CGuiLineTree
def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pScroll( NULL ), m_pRootNode( NULL ), m_pLineTree( NULL ),
    m_nLineHeight( 0 ), m_nLineMargin( 0 ), m_nScrollOffset( 0 ), m_nMaxLine( 0 ), m_nChildXMargin( 0 )


def __del__(self, arg1):
    Destroy()

def Create(self, rect, pParent, nLineHeight=GUILINETREE_DEFAULT_HEIGHT */, nLineMargin=GUILINETREE_DEFAULT_MARGIN */, nChildXMargin=GUILINETREE_DEFAULT_CHILDMARGINX */, nScrollBarWidth=GUILINETREE_DEFAULT_SCROLLBARWIDTH */) -> "RwBool":
    # Create Self Dialog
    m_pLineTree = NTL_NEW gui.CDialog( rect, pParent, GetNtlGuiManager().GetSurfaceManager() )

    # Create Scroll Bar
    rect.SetRectWH( rect.GetWidth() - nScrollBarWidth, 0, nScrollBarWidth, rect.GetHeight() )
    m_pScroll = NTL_NEW gui.CScrollBar( rect, 0, 10, False, m_pLineTree, GetNtlGuiManager().GetSurfaceManager() )
    m_pScroll.SetRange( 0, 0 )
    m_pScroll.Show( True )
    m_slotScrollChanged = m_pScroll.SigValueChanged().Connect( self, CGuiLineTree.OnScrollChanged )
    m_slotScrollMoved = m_pScroll.SigSliderMoved().Connect( self, CGuiLineTree.OnScrollChanged )

    # Data
    m_nMaxLine = ( rect.GetHeight() + 2 * nLineMargin ) / ( nLineMargin + nLineHeight )

    m_nLineHeight = nLineHeight
    m_nLineMargin = nLineMargin
    m_nChildXMargin = nChildXMargin

    # Create Root Node
    m_pRootNode = NTL_NEW CGuiLineTreeNode( self, GUILINETREE_ROOTNODE_ID )
    m_pRootNode.Expand( True )
    m_pRootNode.SetPosX( -nChildXMargin )

    return True

def Destroy(self, arg1) -> "VOID":
    NTL_DELETE( m_pScroll )

    NTL_DELETE( m_pRootNode )

    NTL_DELETE( m_pLineTree )

def AddNode(self, pNode, nParentID=GUILINETREE_ROOTNODE_ID */) -> "VOID":
    if nParentID == GUILINETREE_ROOTNODE_ID:
        m_pRootNode.AddChildNode( pNode )
    else:
        pParentNode = FindNode( nParentID )

        if pParentNode:
            pParentNode.AddChildNode( pNode )

def DeleteNode(self, nID) -> "VOID":
    pNode = FindNode( nID )

    if pNode.GetParentNode():
        pNode.GetParentNode().DeleteChildNode( nID )

def ClearNodes(self, arg1) -> "VOID":
    m_pRootNode.ClearChildNodes()

def FindNode(self, nID) -> "CGuiLineTreeNode":
    return m_pRootNode.FindChildNode( nID )

def OnScrollChanged(self, nNewOffset) -> "VOID":
    m_nScrollOffset = nNewOffset
    RecalcLineID()

def RecalcLineID(self, arg1) -> "VOID":
    nLineCount = m_pRootNode.RecursiveSetLineID( -m_nScrollOffset ) - 1 + m_nScrollOffset

    if m_nScrollOffset > 0 and nLineCount <= m_nMaxLine:
        #m_pScroll->SetRange( 0, m_nScrollOffset );
        #m_pScroll->SetValue( m_nScrollOffset );

        #if( m_nScrollOffset > 0 )
        #{
        #	m_pScroll->Show( true );
        #	m_pScroll->Raise();
        #}
        #else
        #	m_pScroll->Show( false );

        m_nScrollOffset = 0
        m_pScroll.SetRange( 0, 0 )
        m_pScroll.SetValue( 0 )
        m_pRootNode.RecursiveSetLineID( 0 )
    else:
        m_pScroll.SetRange( 0, nLineCount - m_nMaxLine )
        m_pScroll.SetValue( m_nScrollOffset )

        #if( nLineCount - m_nMaxLine > 0 )
        #{
        #	m_pScroll->Show( true );
        #	m_pScroll->Raise();
        #}
        #else
        #	m_pScroll->Show( false );

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
