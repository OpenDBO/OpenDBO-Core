# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/SizingTabCtrlBar.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/SizingTabCtrlBar.cpp` (452 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SizingTabCtrlBar.cpp: Implementierungsdatei
#

from stdafx import *  # noqa: F403 (it is fine)
##include "XCalibur.h"
from ...Resource import *  # noqa: F403 (it is fine)
from SizingTabCtrlBar import *  # noqa: F403 (it is fine)
##include "XffectorView.h"
##include "TrackEditView.h"
##include "ResourceEditorView.h"
##include "MyDib.h"

#  Gdi Buttons..
from SXButton import *  # noqa: F403 (it is fine)
from BtnST import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CSizingTabCtrlBar

def __init__(self):
    m_nActiveTab = 0

def __del__(self):
    self.m_font.DeleteObject()

    while not m_views.IsEmpty():
        pMember = m_views.RemoveHead()
        del pMember

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CSizingTabCtrlBar)
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_NOTIFY(arg0, arg1, arg2):
                def ON_WM_PAINT():
                    def ON_WM_ERASEBKGND():
                        def ON_WM_MOUSEMOVE():
                            def ON_WM_LBUTTONDBLCLK():
                                def ON_WM_LBUTTONDOWN():
                                    def ON_WM_LBUTTONUP():
                                        def ON_WM_RBUTTONDOWN():
                                            def ON_WM_RBUTTONUP():
                                                def ON_WM_WINDOWPOSCHANGED():
                                                    #}}AFX_MSG_MAP
                                                    def END_MESSAGE_MAP():

                                                        def DoDataExchange(self, pDX) -> None:
                                                            CSizingControlBar.DoDataExchange(pDX)
                                                            #{{AFX_DATA_MAP(SetPlayerDialog)
                                                            #}}AFX_DATA_MAP

#///////////////////////////////////////////////////////////////////////////
# CSizingTabCtrlBar
def OnCreate(self, lpCreateStruct) -> "int":
    if CSizingControlBar.OnCreate(lpCreateStruct) == -1:
        return -1

    #Create the Tab Control
    rect: "CRect" = None
    m_tabctrl.Create( WS_VISIBLE | WS_CHILD | TCS_FIXEDWIDTH , rect, self, IDI_TABCTRLBAR)
    m_tabctrl.EnableToolTips()

    #m_tabctrl.SetMinTabWidth( 10 );

    m_images.Create(IDB_TABIMAGE, 32, 1, RGB(255,0,255))
    m_tabctrl.SetImageList(m_images)

    m_font.CreateFont( 6, 6, 0, 0, 0, 0, 0, 0, 0, OUT_DEFAULT_PRECIS, 0, DEFAULT_QUALITY, DEFAULT_PITCH | FF_DONTCARE, "MS Sans Serif" )

    # set "normal" GUI-font
    #	CFont *font = CFont::FromHandle((HFONT)::GetStockObject(DEFAULT_GUI_FONT));
    m_tabctrl.SetFont(m_font)

    CSize size( 8, 24 )
    m_tabctrl.SetItemSize( size )

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CSizingControlBar.OnSize(nType, cx, cy)

    bottom = (IsHorz() or IsFloating()) ? cy - 14: cy - 18

    m_tabctrl.MoveWindow(3, 10, cx - 7, bottom )

    while True:  # was: for(POSITION pos=m_views.GetHeadPosition(); pos; m_views.GetNext(pos))  TODO(snake): figure out what this loop does
        pWnd = m_views.GetAt(pos).pWnd
        pWnd.MoveWindow(4, 38, cx-9, bottom - 31)

    Invalidate( True )

def AddView(self, lpszLabel, pViewClass, pContext) -> "BOOL":

    # #ifdef _DEBUG
    ASSERT_VALID(self)
    ASSERT(pViewClass != None)
    ASSERT(pViewClass.IsDerivedFrom(RUNTIME_CLASS(CWnd)))
    ASSERT(AfxIsValidAddress(pViewClass, len(CRuntimeClass), False))
    # #endif

    context: "CCreateContext" = None
    if pContext == None:
        # if no context specified, generate one from the currently selected
        #  client if possible
        # CView* pOldView = NULL;
        # if (pOldView != NULL && pOldView->IsKindOf(RUNTIME_CLASS(CView)))
        # {
        # // set info about last pane
        # ASSERT(context.m_pCurrentFrame == NULL);
        # context.m_pLastView = pOldView;
        # context.m_pCurrentDoc = pOldView->GetDocument();
        # if (context.m_pCurrentDoc != NULL)
        # context.m_pNewDocTemplate =
        # context.m_pCurrentDoc->GetDocTemplate();
        # }

        # the views are added while the main frame is being created, before it becomes AfxGetMainWnd()
        pMainFrame = GetParentFrame()
        pDoc = pMainFrame ? pMainFrame.GetActiveDocument() : None
        context.m_pCurrentDoc = pDoc

        if context.m_pCurrentDoc != None:
            viewPos = pDoc.GetFirstViewPosition()
            #			CXCViewerView *pView = (CXCViewerView *)pDoc->GetNextView(viewPos);
            #			pMainFrame->SetActiveView (pView);

            context.m_pNewDocTemplate = context.m_pCurrentDoc.GetDocTemplate()

        pContext = context


    pWnd: "CWnd" = None
    TRY
        pWnd = pViewClass.CreateObject()
        if pWnd == None:
            AfxThrowMemoryException()
    def CATCH_ALL(e):
        TRACE0("Out of memory creating a view.\n")
        # Note: DELETE_EXCEPTION(e) not required
        return False
    END_CATCH_ALL

    ASSERT_KINDOF(CWnd, pWnd)
    ASSERT(pWnd.m_hWnd == None)  # not yet created

    dwStyle = AFX_WS_DEFAULT_VIEW
    rect: "CRect" = None
    # Create with the right size and position
    if not pWnd.Create(None, None, dwStyle, rect, self, 0, pContext):
        TRACE0("Warning: couldn't create client pane for view.\n")
        # pWnd will be cleaned up by PostNcDestroy
        return False

    #pWnd->SetWindowPos(&CWnd::wndTop, 0, 0, 0, 0, SWP_HIDEWINDOW | SWP_NOMOVE | SWP_NOREDRAW);

    m_pActiveView = pWnd

    pMember = TCB_ITEM
    pMember.pWnd=pWnd
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    strcpy_s(pMember.szLabel, 32, lpszLabel)
    # #else
    strcpy(pMember.szLabel, lpszLabel)
    # #endif
    m_views.AddTail(pMember)

    nViews = int(m_views.GetCount())
    if nViews!=1:
        #pWnd->EnableWindow(FALSE);
        #pWnd->ShowWindow(SW_HIDE);
        pWnd.SetWindowPos(m_tabctrl, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_HIDEWINDOW )
    else:
        #((CFrameWnd *)GetParent())->SetActiveView((CView *)m_pActiveView);
        if pContext.m_pNewDocTemplate:
            if pContext.m_pNewDocTemplate.IsKindOf(RUNTIME_CLASS(CMultiDocTemplate)):
                (GetParent()).SetActiveView(m_pActiveView)


    tci: "TC_ITEM" = None
    tci.mask = /*TCIF_TEXT |*/ TCIF_IMAGE
    tci.pszText = lpszLabel
    tci.iImage = nViews-1

    m_tabctrl.InsertItem(nViews, tci)

    return True

def RemoveView(self, nView) -> None:
    ASSERT_VALID(self)
    ASSERT(nView >= 0)

    # remove the page from internal list
    m_views.RemoveAt(m_views.FindIndex(nView))

def OnTabSelChange(self, pNMHDR, pResult) -> None:
    SetActiveView(m_tabctrl.GetCurSel())

def SetActiveView(self, nNewTab) -> None:
    ASSERT_VALID(self)
    ASSERT(nNewTab >= 0)

    #CXCViewerView* pView = ((CMainFrame*)AfxGetMainWnd())->pMainView;

    if nNewTab!=-1 and nNewTab!=m_nActiveTab:
        newMember = m_views.GetAt(m_views.FindIndex(nNewTab))
        oldMember = None

        if m_nActiveTab!=-1:
            oldMember=m_views.GetAt(m_views.FindIndex(m_nActiveTab))
            #oldMember->pWnd->EnableWindow(FALSE);
            oldMember.pWnd.SetWindowPos(None, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_HIDEWINDOW | SWP_NOZORDER)
            #oldMember->pWnd->ShowWindow(SW_HIDE);
        #newMember->pWnd->EnableWindow(TRUE);
        #newMember->pWnd->ShowWindow(SW_SHOW);
        #newMember->pWnd->SetFocus();
        newMember.pWnd.SetWindowPos(wndTop, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW )

        m_pActiveView = newMember.pWnd
        (GetParent()).SetActiveView(m_pActiveView)

        m_nActiveTab = nNewTab
        # select the tab (if tab programmatically changed)
        m_tabctrl.SetCurSel(m_nActiveTab)
    else:
        #		if( pView )
        if True:  # scoped block (python does not have those, so here is an if)
            # Redraw view
        return

    # Tab change process...
    # if( m_nActiveTab == 0 )
    # {
    # if( g_TrackEditView )
    # {
    # g_TrackEditView->SetCurrentActionHelperParameter();
    # g_TrackEditView->SetPropertiesWindow();
    # }
    # }
    #
    # if( g_pResourceView ) g_pResourceView->RedrawWindow();
    # if( g_pLeftView ) g_pLeftView->Draw3DScene();
    # if( g_pRightView ) g_pRightView->Draw3DScene();

def SetActiveView(self, pViewClass) -> None:
    ASSERT_VALID(self)
    ASSERT(pViewClass != None)
    ASSERT(pViewClass.IsDerivedFrom(RUNTIME_CLASS(CWnd)))
    ASSERT(AfxIsValidAddress(pViewClass, len(CRuntimeClass), False))

    nNewTab = 0
    while True:  # was: for(POSITION pos=m_views.GetHeadPosition(); pos; m_views.GetNext(pos))  TODO(snake): figure out what this loop does
        pMember = m_views.GetAt(pos)
        if pMember.pWnd.IsKindOf(pViewClass):
            #first hide old first view
            m_pActiveView.EnableWindow(False)
            m_pActiveView.ShowWindow(SW_HIDE)

            # set new active view
            m_pActiveView = pMember.pWnd
            # enable, show, set focus to new view
            m_pActiveView.EnableWindow(True)
            m_pActiveView.ShowWindow(SW_SHOW)
            m_pActiveView.SetFocus()

            (GetParent()).SetActiveView(m_pActiveView)

            m_nActiveTab = nNewTab
            # select the tab
            m_tabctrl.SetCurSel(m_nActiveTab)

            break
        nNewTab += 1

def GetActiveView(self) -> "CView":
    return m_pActiveView

def GetView(self, nView) -> "CView":
    ASSERT_VALID(self)
    ASSERT(nView >= 0)

    # the view may not be added yet: the frame paints while it is still being created
    pos = (nView != -1) ? m_views.FindIndex(nView) : None
    if pos:
        pMember = m_views.GetAt(pos)
        return pMember.pWnd
    else:
        return None

def GetView(self, pViewClass) -> "CView":
    ASSERT_VALID(self)
    ASSERT(pViewClass != None)
    ASSERT(pViewClass.IsDerivedFrom(RUNTIME_CLASS(CWnd)))
    ASSERT(AfxIsValidAddress(pViewClass, len(CRuntimeClass), False))

    while True:  # was: for(POSITION pos=m_views.GetHeadPosition(); pos; m_views.GetNext(pos))  TODO(snake): figure out what this loop does
        pMember = m_views.GetAt(pos)
        if pMember.pWnd.IsKindOf(pViewClass):
            return pMember.pWnd
    return None


def OnEraseBkgnd(self, pDC) -> "BOOL":
    #if (GetActiveView())
    #GetActiveView()->RedrawWindow();//>Invalidate(TRUE);

    return CWnd.OnEraseBkgnd(pDC)

def OnPaint(self) -> None:
    CSizingControlBar.OnPaint()

def OnMouseMove(self, nFlags, point) -> None:
    # Minimap drag process...

    # else...
    CSizingControlBar.OnMouseMove(nFlags, point)

def OnLButtonDblClk(self, nFlags, point) -> None:
    # Minimap dbl click
    # else....
    CSizingControlBar.OnLButtonDblClk(nFlags, point)


def OnLButtonDown(self, nFlags, point) -> None:
    # Minimap lclk process...
    #else
    if True:  # scoped block (python does not have those, so here is an if)
        CSizingControlBar.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    # Minimap lup process...
    # else...
    CSizingControlBar.OnLButtonUp(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:

    CSizingControlBar.OnRButtonDown(nFlags, point)

def OnRButtonUp(self, nFlags, point) -> None:


    CSizingControlBar.OnRButtonUp(nFlags, point)

def OnWindowPosChanged(self, lpwndpos) -> None:
    CSizingControlBar.OnWindowPosChanged(lpwndpos)

    # TODO: Add your message handler code here
