# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MainFrm.cpp` (958 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : implementation of the CMainFrame class
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from ClumpPane import *  # noqa: F403 (it is fine)
from MaterialPane import *  # noqa: F403 (it is fine)
from AnimSetPane import *  # noqa: F403 (it is fine)
from AttackTypePane import *  # noqa: F403 (it is fine)
from BoneEditPane import *  # noqa: F403 (it is fine)
from AnimPlayPane import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from TreePCPane import *  # noqa: F403 (it is fine)
from TreeMob import *  # noqa: F403 (it is fine)
from TreeObjectPane import *  # noqa: F403 (it is fine)
from TreeItemPane import *  # noqa: F403 (it is fine)
from BBoxPane import *  # noqa: F403 (it is fine)
from EnvMapPane import *  # noqa: F403 (it is fine)
from DummyModelPane import *  # noqa: F403 (it is fine)
from LinkEffectPane import *  # noqa: F403 (it is fine)
from ItemViewPane import *  # noqa: F403 (it is fine)
from TreeNPCPane import *  # noqa: F403 (it is fine)
from TreeVehiclePane import *  # noqa: F403 (it is fine)
from NaviMeshPane import *  # noqa: F403 (it is fine)
from VehicleViewPane import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)
from ToolVisualManager import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

TOOLBAR_EDIT_WIDTH = 50
TOOLBAR_FIND_WIDTH = 180
TOOLBAR_FIND_IMAGE = 11 ///< the magnifier, last image of the standard toolbar bitmap

# toolbar ids: AFX_IDW_TOOLBAR + 1 is the status bar, the user toolbars start at + 40 in mfc
IDW_TOOLBAR_TOON = (AFX_IDW_CONTROLBAR_FIRST + 40)
IDW_TOOLBAR_SKIN = (AFX_IDW_CONTROLBAR_FIRST + 41)

THEME_SECTION = _T("Settings")
THEME_ENTRY = _T("Theme")

# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_WM_CLOSE():
                def ON_COMMAND(arg0, OnPaneAnimationplay):
                    def ON_COMMAND(arg0, OnPaneAnimationset):
                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneAnimationplay):
                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneAnimationset):
                                def ON_COMMAND(arg0, OnPaneAttacktype):
                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneAttacktype):
                                        def ON_COMMAND(arg0, OnPaneBboxedit):
                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneBboxedit):
                                                def ON_COMMAND(arg0, OnPaneBoneedit):
                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneBoneedit):
                                                        def ON_COMMAND(arg0, OnPaneClumpedit):
                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneClumpedit):
                                                                def ON_COMMAND(arg0, OnPaneEventproperties):
                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneEventproperties):
                                                                        def ON_COMMAND(arg0, OnPaneMaterialedit):
                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneMaterialedit):
                                                                                def ON_COMMAND(arg0, OnPanePctree):
                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePanePctree):
                                                                                        def ON_COMMAND(arg0, OnPaneMobTree):
                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneMobTree):
                                                                                                def ON_COMMAND(arg0, OnPaneObjecttree):
                                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneObjecttree):
                                                                                                        def ON_COMMAND(arg0, OnPaneDummymodel):
                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneDummymodel):
                                                                                                                def ON_COMMAND(arg0, OnCameraSense):
                                                                                                                    def ON_COMMAND(arg0, OnToonThickness):
                                                                                                                        def ON_COMMAND(arg0, OnToonColor):
                                                                                                                            def ON_COMMAND(arg0, OnHeadSkinColor):
                                                                                                                                def ON_COMMAND(arg0, OnBodySkinColor):
                                                                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateToolBarControl):
                                                                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateToolBarControl):
                                                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateToolBarControl):
                                                                                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateToolBarControl):
                                                                                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateToolBarControl):
                                                                                                                                                        def ON_COMMAND(arg0, OnPaneItemtreee):
                                                                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneItemtreee):
                                                                                                                                                                def ON_COMMAND(arg0, OnPaneEnviromentmap):
                                                                                                                                                                    def ON_COMMAND(arg0, OnPaneItemview):
                                                                                                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneItemview):
                                                                                                                                                                            def ON_COMMAND(arg0, OnPaneNpctree):
                                                                                                                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneNpctree):
                                                                                                                                                                                    def ON_COMMAND(arg0, OnPaneVehicleview):
                                                                                                                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneVehicleview):
                                                                                                                                                                                            def ON_COMMAND(arg0, OnPaneVehicletree):
                                                                                                                                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdatePaneVehicletree):
                                                                                                                                                                                                    def ON_COMMAND(arg0, OnViewToolBarToon):
                                                                                                                                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewToolBarToon):
                                                                                                                                                                                                            def ON_COMMAND(arg0, OnViewToolBarSkin):
                                                                                                                                                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewToolBarSkin):
                                                                                                                                                                                                                    def ON_COMMAND(arg0, OnToolFind):
                                                                                                                                                                                                                        def ON_COMMAND(arg0, OnToolFindFocus):
                                                                                                                                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateToolBarControl):
                                                                                                                                                                                                                                def ON_COMMAND_RANGE(arg0, arg1, OnViewTheme):
                                                                                                                                                                                                                                    def ON_UPDATE_COMMAND_UI_RANGE(arg0, arg1, OnUpdateViewTheme):
                                                                                                                                                                                                                                        def END_MESSAGE_MAP():

                                                                                                                                                                                                                                            static UINT indicators[] =
    ID_SEPARATOR,  # status line indicator
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,

#/ what each docking pane holds: its id (caption string too), view, size and starting side
@dataclass  # was a struct
class SPaneInfo:
    self.nID: "UINT" = None
    self.pViewClass: "CRuntimeClass" = None
    self.nWidth: "int" = None
    self.nHeight: "int" = None
    self.dwAlign: "DWORD" = None

static const SPaneInfo s_aPaneInfo[] =

static_assert(_countof(s_aPaneInfo) == 20, "one entry per CMainFrame::EPane")


# CMainFrame construction/destruction

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_clrToonColor(RGB(0, 0, 0))
    def m_clrHeadSkinColor(arg0) -> ",":
        def m_clrBodySkinColor(arg0) -> ",":
            def m_nThemeID(arg0) -> ",":
                nThemeID = AfxGetApp().GetProfileInt(THEME_SECTION, THEME_ENTRY, ID_VIEW_THEME_DARK)
                if nThemeID == ID_VIEW_THEME_DARK or nThemeID == ID_VIEW_THEME_LIGHT:
                    m_nThemeID = nThemeID

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWndEx.OnCreate(lpCreateStruct) == -1:
        return -1

    # the look comes first, the bars and panes take their metrics from it
    ApplyTheme(m_nThemeID)

    # a menu bar instead of the window menu, so the menus follow the theme
    if not m_wndMenuBar.Create(self):
        TRACE0("Failed to create menu bar\n")
        return -1
    m_wndMenuBar.SetPaneStyle((m_wndMenuBar.GetPaneStyle() & ~CBRS_GRIPPER) | CBRS_SIZE_DYNAMIC | CBRS_TOOLTIPS | CBRS_FLYBY)
    CMFCPopupMenu.SetForceMenuFocus(False)

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("Failed to create status bar\n")
        return -1  # fail to create

    if not CreateToolBars():
        return -1

    EnableDocking(CBRS_ALIGN_ANY)
    # panes can be pinned to the frame sides, docking shows the drop markers
    EnableAutoHidePanes(CBRS_ALIGN_ANY)
    CDockingManager.SetDockingMode(DT_SMART)

    # menu on top, under it standard, toon and skin from the left
    m_wndMenuBar.EnableDocking(CBRS_ALIGN_ANY)
    DockPane(m_wndMenuBar)
    DockPane(m_wndToolBarSkin)
    DockPaneLeftOf(m_wndToolBarToon, m_wndToolBarSkin)
    DockPaneLeftOf(m_wndToolBar, m_wndToolBarToon)

    # dividers wide enough to grab
    CPaneDivider.m_nDefaultWidth = 6

    if not CreatePanes():
        return -1

    DockPanes()

    return 0

def CreateToolBars(self) -> "BOOL":
    dwStyle = WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC

    # locked: every toolbar keeps the image size of its own bitmap
    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, dwStyle, CRect(1, 1, 1, 1), AFX_IDW_TOOLBAR) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME, 0, 0, True):
        return False

    if not m_wndToolBarToon.CreateEx(self, TBSTYLE_FLAT, dwStyle, CRect(1, 1, 1, 1), IDW_TOOLBAR_TOON) or not m_wndToolBarToon.LoadToolBar(IDR_TOOLBAR1, 0, 0, True):
        return False

    if not m_wndToolBarSkin.CreateEx(self, TBSTYLE_FLAT, dwStyle, CRect(1, 1, 1, 1), IDW_TOOLBAR_SKIN) or not m_wndToolBarSkin.LoadToolBar(IDR_TOOLBAR2, 0, 0, True):
        return False

    m_wndToolBar.SetWindowText(_T("Standard"))
    m_wndToolBarToon.SetWindowText(_T("Toon"))
    m_wndToolBarSkin.SetWindowText(_T("Skin"))

    # camera sensitivity and toon thickness are typed in the toolbar
    m_wndToolBarToon.ReplaceButton(ID_TOOL_CAMERA_SENSE, CToolBarEditBox(ID_TOOL_CAMERA_SENSE, -1, ES_AUTOHSCROLL, TOOLBAR_EDIT_WIDTH))
    m_wndToolBarToon.ReplaceButton(ID_TOOL_THICKNESS, CToolBarEditBox(ID_TOOL_THICKNESS, -1, ES_AUTOHSCROLL, TOOLBAR_EDIT_WIDTH))
    CMFCToolBarEditBoxButton.SetContentsAll(ID_TOOL_CAMERA_SENSE, _T("2.0"))
    CMFCToolBarEditBoxButton.SetContentsAll(ID_TOOL_THICKNESS, _T("1.0"))

    # the model search, at the end of the standard toolbar
    m_wndToolBar.InsertSeparator()
    m_wndToolBar.InsertButton(CMFCToolBarButton(ID_TOOL_FIND_FOCUS, TOOLBAR_FIND_IMAGE, None, False, True))
    m_wndToolBar.InsertButton(CToolBarEditBox(ID_TOOL_FIND, -1, ES_AUTOHSCROLL, TOOLBAR_FIND_WIDTH))

    # the color buttons keep the image of the toolbar bitmap, with the color under it
    @dataclass  # was a struct
    class SColorButton:
        self.pToolBar: "CMFCToolBar" = None
        self.nID: "UINT" = None
        self.clr: "COLORREF" = None
        self.bMoreColors: "BOOL" = None
    const SColorButton aColorButton[] =
    for i in range(0, _countof(aColorButton)):
        info = aColorButton[i]

        nIndex = info.pToolBar.CommandToIndex(info.nID)
        if nIndex < 0:
            continue

        CMFCColorMenuButton button(info.nID, None)
        button.SetImage(info.pToolBar.GetButton(nIndex).GetImage())
        button.SetColor(info.clr, False)
        if info.bMoreColors:
            button.EnableOtherButton(_T("More Colors..."))

        info.pToolBar.ReplaceButton(info.nID, button)

    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    m_wndToolBarToon.EnableDocking(CBRS_ALIGN_ANY)
    m_wndToolBarSkin.EnableDocking(CBRS_ALIGN_ANY)
    return True

def CreatePanes(self) -> "BOOL":
    for i in range(0, PANE_COUNT):
        info = s_aPaneInfo[i]
        if not m_aPane[i].Create(self, info.nID, info.pViewClass, CSize(info.nWidth, info.nHeight), info.dwAlign):
            TRACE1("Failed to create docking pane %u\n", info.nID)
            return False

        m_aPane[i].EnableDocking(CBRS_ALIGN_ANY)

    return True

def DockPanes(self) -> None:
    # the sides take the whole height, the playback bar sits between them under the view

    # left: the model lists as tabs, under them clump, material, dummy and env map as tabs
    pTreeTabs = None
    DockPane(m_aPane[PANE_TREEPC])
    m_aPane[PANE_TREEMOB].AttachToTabWnd(m_aPane[PANE_TREEPC], DM_SHOW, False, pTreeTabs)
    m_aPane[PANE_TREEOBJECT].AttachToTabWnd(pTreeTabs, DM_SHOW, False)
    m_aPane[PANE_TREENPC].AttachToTabWnd(pTreeTabs, DM_SHOW, False)
    m_aPane[PANE_TREEITEM].AttachToTabWnd(pTreeTabs, DM_SHOW, False)
    m_aPane[PANE_TREEVEHICLE].AttachToTabWnd(pTreeTabs, DM_SHOW, False)
    m_aPane[PANE_TREEPC].ShowPane(True, False, True)

    pClumpTabs = None
    m_aPane[PANE_CLUMP].DockToWindow(pTreeTabs, CBRS_ALIGN_BOTTOM)
    m_aPane[PANE_MATERIAL].AttachToTabWnd(m_aPane[PANE_CLUMP], DM_SHOW, False, pClumpTabs)
    m_aPane[PANE_DUMMY].AttachToTabWnd(pClumpTabs, DM_SHOW, False)
    m_aPane[PANE_ENVMAP].AttachToTabWnd(pClumpTabs, DM_SHOW, False)
    m_aPane[PANE_CLUMP].ShowPane(True, False, True)

    # right: animations (item and vehicle views with them), under them the event properties,
    # attack type, bones (navi mesh for objects), link effects and bbox as tabs
    pAnimSetTabs = None
    DockPane(m_aPane[PANE_ANIMSET])
    m_aPane[PANE_ITEMVIEW].AttachToTabWnd(m_aPane[PANE_ANIMSET], DM_SHOW, False, pAnimSetTabs)
    m_aPane[PANE_VEHICLEVIEW].AttachToTabWnd(pAnimSetTabs, DM_SHOW, False)
    m_aPane[PANE_ANIMSET].ShowPane(True, False, True)

    pPropertyTabs = None
    m_aPane[PANE_PROPERTIES].DockToWindow(pAnimSetTabs, CBRS_ALIGN_BOTTOM)
    m_aPane[PANE_ATTACKTYPE].AttachToTabWnd(m_aPane[PANE_PROPERTIES], DM_SHOW, False, pPropertyTabs)
    m_aPane[PANE_BONEEDIT].AttachToTabWnd(pPropertyTabs, DM_SHOW, False)
    m_aPane[PANE_NAVI].AttachToTabWnd(pPropertyTabs, DM_SHOW, False)
    m_aPane[PANE_LINKEFFECT].AttachToTabWnd(pPropertyTabs, DM_SHOW, False)
    m_aPane[PANE_BBOX].AttachToTabWnd(pPropertyTabs, DM_SHOW, False)
    m_aPane[PANE_PROPERTIES].ShowPane(True, False, True)

    # bottom: the animation playback bar
    DockPane(m_aPane[PANE_ANIMPLAY])

    # closed until opened from the menu or toolbar, as before
    m_aPane[PANE_ENVMAP].ShowPane(False, False, False)
    m_aPane[PANE_ITEMVIEW].ShowPane(False, False, False)
    m_aPane[PANE_VEHICLEVIEW].ShowPane(False, False, False)
    SetVisibleNaviPane(False)

    RecalcLayout()

def FindPane(self, nPaneID) -> "CViewDockPane":
    for i in range(0, PANE_COUNT):
        if s_aPaneInfo[i].nID == nPaneID:
            return &m_aPane[i]

    return None

def ShowViewPane(self, nPaneID, bShow) -> None:
    pPane = FindPane(nPaneID)
    if pPane and pPane.GetSafeHwnd():
        pPane.ShowPane(bShow, False, bShow)

def UpdateViewPaneCheck(self, nPaneID, pCmdUI) -> None:
    pPane = FindPane(nPaneID)
    pCmdUI.SetCheck(pPane and pPane.GetSafeHwnd() and pPane.IsVisible())

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWndEx.PreCreateWindow(cs):
        return False

    # the caption is the name of the tool only, the document has no name
    cs.style = WS_OVERLAPPED | WS_CAPTION
    | WS_THICKFRAME | WS_MINIMIZEBOX | WS_MAXIMIZEBOX | WS_MAXIMIZE | WS_SYSMENU

    cs.style |= WS_CLIPCHILDREN|WS_CLIPSIBLINGS
    return True

def OnCmdMsg(self, nID, nCode, pExtra, pHandlerInfo) -> "BOOL":
    if CFrameWndEx.OnCmdMsg(nID, nCode, pExtra, pHandlerInfo):
        return True

    # the panes are views without a document, the document still gets the commands while one of them is active
    pView = DYNAMIC_DOWNCAST(CView, GetDlgItem(AFX_IDW_PANE_FIRST))
    if pView and pView != GetActiveView() and pView.GetDocument():
        return pView.GetDocument().OnCmdMsg(nID, nCode, pExtra, pHandlerInfo)

    return False


# CMainFrame diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWndEx.AssertValid()

def Dump(self, dc) -> None:
    CFrameWndEx.Dump(dc)

# #endif //_DEBUG


# CMainFrame message handlers

def OnClose(self) -> None:

    # 종료시 저장할것인지 확인한다.
    GetSafeInstance(CTreePCPane).OnShowSaveForChanges()
    GetSafeInstance(CTreeItemPane).OnShowSaveForChanges()
    GetSafeInstance(CTreeObjectPane).OnShowSaveForChanges()

    CFrameWndEx.OnClose()

def OnPaneAnimationplay(self) -> None:
    ShowViewPane(IDR_PANE_ANIMPLAY, True)

def OnUpdatePaneAnimationplay(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_ANIMPLAY, pCmdUI)

def OnPaneAnimationset(self) -> None:
    ShowViewPane(IDR_PANE_ANIMSET, True)

def OnUpdatePaneAnimationset(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_ANIMSET, pCmdUI)

def OnPaneAttacktype(self) -> None:
    ShowViewPane(IDR_PANE_ATTACKTYPE, True)

def OnUpdatePaneAttacktype(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_ATTACKTYPE, pCmdUI)

def OnPaneBboxedit(self) -> None:
    ShowViewPane(IDR_PANE_BBOX, True)

def OnUpdatePaneBboxedit(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_BBOX, pCmdUI)

def OnPaneBoneedit(self) -> None:
    ShowViewPane(IDR_PANE_BONEEDIT, True)

def OnUpdatePaneBoneedit(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_BONEEDIT, pCmdUI)

def OnPaneClumpedit(self) -> None:
    ShowViewPane(IDR_PANE_CLUMP, True)

def OnUpdatePaneClumpedit(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_CLUMP, pCmdUI)

def OnPaneEventproperties(self) -> None:
    ShowViewPane(IDR_PANE_PROPERTIES, True)

def OnUpdatePaneEventproperties(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_PROPERTIES, pCmdUI)

def OnPaneMaterialedit(self) -> None:
    ShowViewPane(IDR_PANE_MATERIAL, True)

def OnUpdatePaneMaterialedit(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_MATERIAL, pCmdUI)

def OnPanePctree(self) -> None:
    ShowViewPane(IDR_PANE_TREEPC, True)

def OnUpdatePanePctree(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_TREEPC, pCmdUI)

def OnPaneMobTree(self) -> None:
    ShowViewPane(IDR_PANE_TREEMOB, True)

def OnUpdatePaneMobTree(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_TREEMOB, pCmdUI)

def OnPaneObjecttree(self) -> None:
    ShowViewPane(IDR_PANE_TREEOBJECT, True)

def OnUpdatePaneObjecttree(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_TREEOBJECT, pCmdUI)

def OnPaneDummymodel(self) -> None:
    ShowViewPane(IDR_PANE_DUMMY, True)

def OnUpdatePaneDummymodel(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_DUMMY, pCmdUI)

def OnPaneItemtreee(self) -> None:
    ShowViewPane(IDR_PANE_TREEITEM, True)

def OnUpdatePaneItemtreee(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_TREEITEM, pCmdUI)

def OnPaneEnviromentmap(self) -> None:
    ShowViewPane(IDR_PANE_ENVMAP, True)

def OnPaneItemview(self) -> None:
    pPane = FindPane(IDR_PANE_ITEMVIEW)
    ShowViewPane(IDR_PANE_ITEMVIEW, not pPane.IsVisible())

def OnUpdatePaneItemview(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_ITEMVIEW, pCmdUI)

def OnPaneVehicleview(self) -> None:
    pPane = FindPane(IDR_PANE_VEHICLEVIEW)
    ShowViewPane(IDR_PANE_VEHICLEVIEW, not pPane.IsVisible())

def OnUpdatePaneVehicleview(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_VEHICLEVIEW, pCmdUI)

def OnPaneNpctree(self) -> None:
    ShowViewPane(IDR_PANE_TREENPC, True)

def OnUpdatePaneNpctree(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_TREENPC, pCmdUI)

def OnPaneVehicletree(self) -> None:
    ShowViewPane(IDR_PANE_TREEVEHICLE, True)

def OnUpdatePaneVehicletree(self, pCmdUI) -> None:
    UpdateViewPaneCheck(IDR_PANE_TREEVEHICLE, pCmdUI)

def ToggleToolBar(self, toolBar) -> None:
    ShowPane(toolBar, not toolBar.IsVisible(), False, False)
    RecalcLayout()

def OnViewToolBarToon(self) -> None:
    ToggleToolBar(m_wndToolBarToon)

def OnUpdateViewToolBarToon(self, pCmdUI) -> None:
    pCmdUI.SetCheck(m_wndToolBarToon.IsVisible())

def OnViewToolBarSkin(self) -> None:
    ToggleToolBar(m_wndToolBarSkin)

def OnUpdateViewToolBarSkin(self, pCmdUI) -> None:
    pCmdUI.SetCheck(m_wndToolBarSkin.IsVisible())

def ApplyTheme(self, nThemeID) -> None:
    m_nThemeID = (nThemeID == ID_VIEW_THEME_LIGHT) ? ID_VIEW_THEME_LIGHT : ID_VIEW_THEME_DARK

    # the palette first: the visual manager takes its colors from it when it is made
    UITheme.SetDark(m_nThemeID == ID_VIEW_THEME_DARK)

    # plain tabs, drawn flat by the visual manager; set before it resets the tab groups
    CTabbedPane.m_StyleTabWnd = CMFCTabCtrl.STYLE_3D
    CMFCVisualManager.SetDefaultManager(RUNTIME_CLASS(CToolVisualManager))

    # a new visual manager puts the docking back to the plain one
    CDockingManager.SetDockingMode(DT_SMART)

    # also themes the controls and redraws every window
    if GetSafeHwnd():
        UITheme.ApplyToAllWindows()

def OnViewTheme(self, nID) -> None:
    wait: "CWaitCursor" = None
    ApplyTheme(nID)
    AfxGetApp().WriteProfileInt(THEME_SECTION, THEME_ENTRY, m_nThemeID)

def OnUpdateViewTheme(self, pCmdUI) -> None:
    pCmdUI.SetRadio(pCmdUI.m_nID == m_nThemeID)

def OnUpdateToolBarControl(self, pCmdUI) -> None:
    pCmdUI.Enable(True)

def OnCameraSense(self) -> None:
    if not CModelToolApplication.GetInstance():
        return

    # sent at every key typed, only a complete positive value is applied
    fCameraSense = atof(CMFCToolBarEditBoxButton.GetContentsAll(ID_TOOL_CAMERA_SENSE))
    if fCameraSense <= 0.0:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    if pCamera:
        pCamera.SetRatioDistance(fCameraSense)

def OnToonThickness(self) -> None:
    ApplyToonInk()

def OnToonColor(self) -> None:
    m_clrToonColor = CMFCColorMenuButton.GetColorByCmdID(ID_TOOL_TOONCOLOR)
    ApplyToonInk()

def ApplyToonInk(self) -> None:
    if not CModelToolApplication.GetInstance():
        return

    # sent at every key typed: only a complete positive thickness is applied
    strThickness = CMFCToolBarEditBoxButton.GetContentsAll(ID_TOOL_THICKNESS)
    strThickness.Trim()
    fThickness = atof(strThickness)
    if fThickness <= 0.0:
        return

    color = [GetRValue(m_clrToonColor), GetGValue(m_clrToonColor), GetBValue(m_clrToonColor), 255]
    CModelToolApplication.GetInstance().SetToonInk(fThickness, color)

def FocusToolBarEdit(self, nID) -> None:
    pEdit = CMFCToolBarEditBoxButton.GetByCmd(nID)
    if pEdit and pEdit.GetEditBox():
        pEdit.GetEditBox().SetFocus()
        pEdit.GetEditBox().SetSel(0, -1)

def OnHeadSkinColor(self) -> None:
    m_clrHeadSkinColor = CMFCColorMenuButton.GetColorByCmdID(ID_TOOLBAR_HEADSKINCOLOR)
    ApplyHeadSkinColor()

def OnBodySkinColor(self) -> None:
    m_clrBodySkinColor = CMFCColorMenuButton.GetColorByCmdID(ID_TOOLBAR_BODYSKINCOLOR)
    ApplyBodySkinColor()

def ApplyHeadSkinColor(self) -> None:
    if CModelToolApplication.GetInstance() and CModelToolApplication.GetInstance().GetEditChar():
        CModelToolApplication.GetInstance().GetEditChar().SetHeadColor(GetRValue(m_clrHeadSkinColor), GetGValue(m_clrHeadSkinColor), GetBValue(m_clrHeadSkinColor))

def ApplyBodySkinColor(self) -> None:
    if CModelToolApplication.GetInstance() and CModelToolApplication.GetInstance().GetEditChar():
        CModelToolApplication.GetInstance().GetEditChar().SetSkinColor(GetRValue(m_clrBodySkinColor), GetGValue(m_clrBodySkinColor), GetBValue(m_clrBodySkinColor))

#/ the next item of the tree, in the order it shows them expanded
def NextTreeItem(tree, hItem) -> "HTREEITEM":
    if hItem == None:
        return tree.GetRootItem()

    hChild = tree.GetChildItem(hItem)
    if hChild:
        return hChild

    while hItem:
        hNext = tree.GetNextSiblingItem(hItem)
        if hNext:
            return hNext
        hItem = tree.GetParentItem(hItem)

    return None

#/ the first model after hAfter whose name holds the text, once round the tree
def FindTreeItem(tree, strText, hAfter) -> "HTREEITEM":
    strText.MakeUpper()

    hItem = hAfter
    nCount = tree.GetCount()
    for i in range(0, nCount + 1):
        hItem = NextTreeItem(tree, hItem)
        if hItem == None:
            hItem = tree.GetRootItem()
        if hItem == None:
            return None

        # the models, not their folders
        if tree.ItemHasChildren(hItem) or tree.GetParentItem(hItem) == None:
            continue

        strName = tree.GetItemText(hItem)
        strName.MakeUpper()
        if strName.Find(strText) >= 0:
            return hItem

    return None

def GetOpenModelTree(self, ppView) -> "CTreeCtrl":
    aTree = [ IDR_PANE_TREEPC, IDR_PANE_TREEMOB, IDR_PANE_TREENPC, IDR_PANE_TREEVEHICLE, IDR_PANE_TREEITEM, IDR_PANE_TREEOBJECT ]
    for i in range(0, _countof(aTree)):
        # the tab on top of its group
        pPane = FindPane(aTree[i])
        pView = pPane ? pPane.GetView() : None
        if pView == None or not pView.IsWindowVisible():
            continue

        pTree = None
        if CTreePCPane* pCharacterTree = DYNAMIC_DOWNCAST(CTreePCPane, pView):
            pTree = pCharacterTree.GetTreeCtrl()
        elif CTreeItemPane* pItemTree = DYNAMIC_DOWNCAST(CTreeItemPane, pView):
            pTree = pItemTree.GetScriptTree()
        elif CTreeObjectPane* pObjectTree = DYNAMIC_DOWNCAST(CTreeObjectPane, pView):
            pTree = pObjectTree.GetScriptTree()

        if pTree:
            if ppView:
                *ppView = pView
            return pTree

    return None

def FindModel(self, bOpen) -> None:
    pView = None
    pTree = GetOpenModelTree(pView)
    if pTree == None:
        return

    strText = CMFCToolBarEditBoxButton.GetContentsAll(ID_TOOL_FIND)
    strText.Trim()
    if strText.IsEmpty():
        pTree.SelectDropTarget(None)
        return

    hFound = None
    if bOpen:
        # the one found while typing, then the next ones after the open model
        hFound = pTree.GetDropHilightItem()
        if hFound == None:
            hFound = FindTreeItem(*pTree, strText, pTree.GetSelectedItem())
    else:
        hFound = FindTreeItem(*pTree, strText, None)

    if hFound == None:
        pTree.SelectDropTarget(None)
        MessageBeep(MB_OK)
        return

    pTree.EnsureVisible(hFound)
    if not bOpen:
        pTree.SelectDropTarget(hFound)
        return

    pTree.SelectDropTarget(None)

    # the pane sets the mode of the tool (character, item, object) when it gets the focus
    pFind = CMFCToolBarEditBoxButton.GetByCmd(ID_TOOL_FIND)
    pView.SetFocus()
    pTree.SelectItem(hFound)
    if pFind and pFind.GetEditBox():
        pFind.GetEditBox().SetFocus()

def OnToolFindFocus(self) -> None:
    FocusToolBarEdit(ID_TOOL_FIND)

def OnToolFind(self) -> None:
    # every key typed: the first match is shown, it opens with Enter
    FindModel(False)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and (pMsg.wParam == VK_RETURN or pMsg.wParam == VK_ESCAPE):
        pFind = CMFCToolBarEditBoxButton.GetByCmd(ID_TOOL_FIND)
        if pFind and pFind.GetEditBox() and pMsg.hwnd == pFind.GetEditBox().GetSafeHwnd():
            if pMsg.wParam == VK_RETURN:
                FindModel(True)
            else:
                pFind.GetEditBox().SetWindowText(_T(""))
                pTree = GetOpenModelTree(None)
                if pTree:
                    pTree.SelectDropTarget(None)
            return True

    return CFrameWndEx.PreTranslateMessage(pMsg)

def FillTreesFromData(self) -> None:

    aCharacterTree = [ IDR_PANE_TREEPC, IDR_PANE_TREEMOB, IDR_PANE_TREENPC, IDR_PANE_TREEVEHICLE ]
    for i in range(0, _countof(aCharacterTree)):
        pPane = FindPane(aCharacterTree[i])
        pTree = pPane ? DYNAMIC_DOWNCAST(CTreePCPane, pPane.GetView()) : None
        if pTree:
            pTree.FillFromData()

    pPane = FindPane(IDR_PANE_TREEITEM)
    pItemTree = pPane ? DYNAMIC_DOWNCAST(CTreeItemPane, pPane.GetView()) : None
    if pItemTree:
        pItemTree.FillFromData()

    pPane = FindPane(IDR_PANE_TREEOBJECT)
    pObjectTree = pPane ? DYNAMIC_DOWNCAST(CTreeObjectPane, pPane.GetView()) : None
    if pObjectTree:
        pObjectTree.FillFromData()

def SetVisibleNaviPane(self, bVisible) -> None:
    ShowViewPane(IDR_PANE_NAVI, bVisible)
    ShowViewPane(IDR_PANE_BONEEDIT, not bVisible)
