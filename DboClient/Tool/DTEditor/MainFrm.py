# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/MainFrm.cpp` (587 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : implementation of the CMainFrame class
#

from stdafx import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLCENode import *  # noqa: F403 (it is fine)

# DTEdit
from DTEditor import *  # noqa: F403 (it is fine)
from DTEditorDoc import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)

from ViewControlDlg import *  # noqa: F403 (it is fine)
from DirectionPane import *  # noqa: F403 (it is fine)
from DirectionPropController import *  # noqa: F403 (it is fine)
from DirectionPropEffect import *  # noqa: F403 (it is fine)
from DirectionPropSound import *  # noqa: F403 (it is fine)
from DirectionPropRefreeView import *  # noqa: F403 (it is fine)
from SoundOption import *  # noqa: F403 (it is fine)

# ToolUI
from UITheme import *  # noqa: F403 (it is fine)
from ToolVisualManager import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

THEME_SECTION = _T("Settings")
THEME_ENTRY = _T("Theme")


# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_WM_DESTROY():
                def ON_COMMAND(arg0, arg1):
                    def ON_COMMAND_RANGE(arg0, arg1, OnViewTheme):
                        def ON_UPDATE_COMMAND_UI_RANGE(arg0, arg1, OnUpdateViewTheme):

                            def ON_COMMAND(arg0, OnSplinemarkControlline):
                                def ON_COMMAND(arg0, OnSplinemarkCurveline):
                                    def ON_COMMAND(arg0, OnSplinemarkCurverotateline):
                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateSplinemarkControlline):
                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateSplinemarkCurveline):
                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateSplinemarkCurverotateline):
                                                    def ON_COMMAND(arg0, OnRenderviewWorldrenderOnoff):
                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateRenderviewWorldrenderOnoff):
                                                            def ON_COMMAND(arg0, OnWorldChange):
                                                                def ON_COMMAND(arg0, OnAvatrRaceClassGender):
                                                                    def ON_COMMAND(arg0, OnAvatarTeleport):
                                                                        def ON_COMMAND(arg0, OnAvatarSpeed):
                                                                            def ON_COMMAND(arg0, OnOptionSound):
                                                                                def ON_COMMAND(arg0, OnSplinemarkCurveCustomdataVisible):
                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateSplinemarkCurveCustomdataVisible):

                                                                                        def END_MESSAGE_MAP():

                                                                                            static UINT indicators[] =
    ID_SEPARATOR,  # status line indicator
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,


# CMainFrame construction/destruction

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_nThemeID(ID_VIEW_THEME_DARK)
    ,m_pDirectionPane(None)
,m_pDirectionController(None)
,m_pDirectionPropEffect(None)
,m_pDirectionPropSound(None)
,m_pDirectionPropRefree(None)
    nThemeID = AfxGetApp().GetProfileInt(THEME_SECTION, THEME_ENTRY, ID_VIEW_THEME_DARK)
    if nThemeID == ID_VIEW_THEME_DARK or nThemeID == ID_VIEW_THEME_LIGHT:
        m_nThemeID = nThemeID

def __del__(self):
    NTL_DELETE(m_pDirectionPane)
    NTL_DELETE(m_pDirectionController)
    NTL_DELETE(m_pDirectionPropEffect)
    NTL_DELETE(m_pDirectionPropSound)


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWndEx.OnCreate(lpCreateStruct) == -1:
        return -1

    # the look comes first, the bars and panes take their metrics from it
    ApplyTheme(m_nThemeID)

    if not m_wndMenuBar.Create(self):
        TRACE0("Failed to create menu bar\n")
        return -1
    m_wndMenuBar.SetPaneStyle((m_wndMenuBar.GetPaneStyle() & ~CBRS_GRIPPER) | CBRS_SIZE_DYNAMIC | CBRS_TOOLTIPS | CBRS_FLYBY)
    CMFCPopupMenu.SetForceMenuFocus(False)

    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME, 0, 0, True):
        TRACE0("Failed to create toolbar\n")
        return -1
    m_wndToolBar.SetWindowText(_T("Standard"))

    # the edit mode toolbar: the camera mode combo
    if not m_wndEditMode.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndEditMode.LoadToolBar(IDR_EDIT_MODE_TOOLBAR, 0, 0, True):
        TRACE0("Failed to create edit mode toolbar\n")
        return -1
    m_wndEditMode.SetWindowText(_T("EditMode Bar"))

    CMFCToolBarComboBoxButton comboEditMode(ID_EDIT_MODE_COMBO, -1, CBS_DROPDOWNLIST, 150)
    comboEditMode.AddItem(_T("Third Camera"), EDIT_MODE_THIRD_CAMERA)
    comboEditMode.AddItem(_T("Free Camera"), EDIT_MODE_FREE_CAMERA)
    comboEditMode.SelectItem(0)
    m_wndEditMode.ReplaceButton(ID_EDIT_MODE_COMBO, comboEditMode)

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("Failed to create status bar\n")
        return -1  # fail to create

    EnableDocking(CBRS_ALIGN_ANY)
    EnableAutoHidePanes(CBRS_ALIGN_ANY)

    m_wndMenuBar.EnableDocking(CBRS_ALIGN_ANY)
    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    m_wndEditMode.EnableDocking(CBRS_ALIGN_ANY)
    DockPane(m_wndMenuBar)
    DockPane(m_wndToolBar)
    DockPaneLeftOf(m_wndEditMode, m_wndToolBar)

    # dividers wide enough to grab
    CPaneDivider.m_nDefaultWidth = 6

    if not CreatePanes():
        return -1

    DockPanes()

    # 연출 관련 클래스
    m_pDirectionPane = NTL_NEW CDirectionPane
    m_pDirectionController = NTL_NEW CDirectionPropController
    m_pDirectionPropEffect = NTL_NEW CDirectionPropEffect
    m_pDirectionPropSound = NTL_NEW CDirectionPropSound

    # the panes are windows of their own, shown inside the docking panes
    dwPaneStyle = WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS

    if not m_ObjectPane.Create(_T("STATIC"), None, dwPaneStyle, CRect(0, 0, 0, 0), m_hostSpline, 0):
        return -1
    m_hostSpline.Attach(m_ObjectPane)

    if not m_PropertyPane.Create(_T("STATIC"), None, dwPaneStyle, CRect(0, 0, 0, 0), m_hostProperties, 0):
        return -1
    m_hostProperties.Attach(m_PropertyPane)

    if not m_SkillPane.Create(_T("STATIC"), None, dwPaneStyle, CRect(0, 0, 0, 0), m_hostSkill, 0):
        return -1
    m_hostSkill.Attach(m_SkillPane)

    if not m_BotPane.Create(_T("STATIC"), None, dwPaneStyle, CRect(0, 0, 0, 0), m_hostBot, 0):
        return -1
    m_hostBot.Attach(m_BotPane)

    if not m_pDirectionPane.Create(_T("STATIC"), None, dwPaneStyle, CRect(0, 0, 0, 0), m_hostDirection, 0):
        return -1
    m_hostDirection.Attach(m_pDirectionPane)

    if not m_ScriptPane.Create(_T("STATIC"), None, dwPaneStyle, CRect(0, 0, 0, 0), m_hostScript, 0):
        return -1
    m_hostScript.Attach(m_ScriptPane)

    if not m_ControlPane.Create(IDD_CONTROL_PANE, m_hostControl):
        return -1
    m_hostControl.Attach(m_ControlPane)

    UITheme.ApplyToAllWindows()

    return 0

def OnApplicationCreated(self) -> None:
    # the frame may be gone already: closed while the application was asking for the world
    if not GetSafeHwnd():
        return

    m_SkillPane.InitSkill()
    m_BotPane.InitBot()
    m_ScriptPane.LinkLuaErrorHandler()

def CreatePanes(self) -> "BOOL":
    if not m_hostControl.Create(self, IDR_PANE_CONTROL, CSize(300, 200), CBRS_BOTTOM):
        return False
    if not m_hostScript.Create(self, IDR_PANE_SCRIPT, CSize(300, 200), CBRS_BOTTOM):
        return False
    if not m_hostSpline.Create(self, IDR_PANE_OPTIONS, CSize(300, 300), CBRS_RIGHT):
        return False
    if not m_hostSkill.Create(self, IDR_PANE_SKILL, CSize(300, 300), CBRS_RIGHT):
        return False
    if not m_hostBot.Create(self, IDR_PANE_BOT, CSize(300, 300), CBRS_RIGHT):
        return False
    if not m_hostDirection.Create(self, IDR_DIRECTION_PANE, CSize(300, 300), CBRS_RIGHT):
        return False
    if not m_hostProperties.Create(self, IDR_PANE_PROPERTIES, CSize(300, 300), CBRS_RIGHT):
        return False

    m_hostControl.EnableDocking(CBRS_ALIGN_ANY)
    m_hostScript.EnableDocking(CBRS_ALIGN_ANY)
    m_hostSpline.EnableDocking(CBRS_ALIGN_ANY)
    m_hostSkill.EnableDocking(CBRS_ALIGN_ANY)
    m_hostBot.EnableDocking(CBRS_ALIGN_ANY)
    m_hostDirection.EnableDocking(CBRS_ALIGN_ANY)
    m_hostProperties.EnableDocking(CBRS_ALIGN_ANY)
    return True

def DockPanes(self) -> None:
    # right: the spline, skill, bot and direction panes as tabs, the properties under them
    pTabs = None
    DockPane(m_hostSpline)
    m_hostSkill.AttachToTabWnd(m_hostSpline, DM_SHOW, False, pTabs)
    m_hostBot.AttachToTabWnd(m_hostSpline, DM_SHOW, False, pTabs)
    m_hostDirection.AttachToTabWnd(m_hostSpline, DM_SHOW, False, pTabs)
    m_hostSpline.ShowPane(True, False, True)

    m_hostProperties.DockToWindow(pTabs, CBRS_ALIGN_BOTTOM)

    # bottom: the control pane, the script as its other tab
    pBottomTabs = None
    DockPane(m_hostControl)
    m_hostScript.AttachToTabWnd(m_hostControl, DM_SHOW, False, pBottomTabs)
    m_hostControl.ShowPane(True, False, True)

    RecalcLayout()

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWndEx.PreCreateWindow(cs):
        return False
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    cs.style |= WS_CLIPCHILDREN|WS_CLIPSIBLINGS
    return True

def OnDestroy(self) -> None:
    CFrameWndEx.OnDestroy()


# CMainFrame diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWndEx.AssertValid()

def Dump(self, dc) -> None:
    CFrameWndEx.Dump(dc)

# #endif //_DEBUG


# CMainFrame message handlers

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

def OnSplinemarkControlline(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    byMarkFlags = CNtlDTRender.GetRenderMarkFlags()
    if byMarkFlags & DT_RENDER_MARK_CONTROL_POINT:
        CNtlDTRender.ExcludeRenderMarkFlag(DT_RENDER_MARK_CONTROL_POINT)
    else:
        CNtlDTRender.IncludeRenderMarkFlag(DT_RENDER_MARK_CONTROL_POINT)

def OnSplinemarkCurveline(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    byMarkFlags = CNtlDTRender.GetRenderMarkFlags()
    if byMarkFlags & DT_RENDER_MARK_CURVE_POINT:
        CNtlDTRender.ExcludeRenderMarkFlag(DT_RENDER_MARK_CURVE_POINT)
    else:
        CNtlDTRender.IncludeRenderMarkFlag(DT_RENDER_MARK_CURVE_POINT)

def OnSplinemarkCurverotateline(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    byMarkFlags = CNtlDTRender.GetRenderMarkFlags()
    if byMarkFlags & DT_RENDER_MARK_CURVE_ROTATE:
        CNtlDTRender.ExcludeRenderMarkFlag(DT_RENDER_MARK_CURVE_ROTATE)
    else:
        CNtlDTRender.IncludeRenderMarkFlag(DT_RENDER_MARK_CURVE_ROTATE)

def OnUpdateSplinemarkControlline(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.

    byMarkFlags = CNtlDTRender.GetRenderMarkFlags()
    if byMarkFlags & DT_RENDER_MARK_CONTROL_POINT:
        pCmdUI.SetCheck(True)
    else:
        pCmdUI.SetCheck(False)

def OnSplinemarkCurveCustomdataVisible(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if IsCustomDataRender():
        EnableCustomDataRender(False)
    else:
        EnableCustomDataRender(True)

def OnUpdateSplinemarkCurveCustomdataVisible(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    if IsCustomDataRender():
        pCmdUI.SetCheck(True)
    else:
        pCmdUI.SetCheck(False)


def OnUpdateSplinemarkCurveline(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.

    byMarkFlags = CNtlDTRender.GetRenderMarkFlags()
    if byMarkFlags & DT_RENDER_MARK_CURVE_POINT:
        pCmdUI.SetCheck(True)
    else:
        pCmdUI.SetCheck(False)

def OnUpdateSplinemarkCurverotateline(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    byMarkFlags = CNtlDTRender.GetRenderMarkFlags()
    if byMarkFlags & DT_RENDER_MARK_CURVE_ROTATE:
        pCmdUI.SetCheck(True)
    else:
        pCmdUI.SetCheck(False)

def OnRenderviewWorldrenderOnoff(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    CNtlPLGlobal.m_bWorldTerrainVisible = not CNtlPLGlobal.m_bWorldTerrainVisible

def OnUpdateRenderviewWorldrenderOnoff(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    if CNtlPLGlobal.m_bWorldTerrainVisible:
        pCmdUI.SetCheck(True)
    else:
        pCmdUI.SetCheck(False)


def OnSelchangeEditMode(self) -> None:
    pCombo = CMFCToolBarComboBoxButton.GetByCmd(ID_EDIT_MODE_COMBO)
    if pCombo == None:
        return

    nCurSel = pCombo.GetCurSel()

    SetEditModeType( nCurSel )

    if GetEditModeType() == EDIT_MODE_FREE_CAMERA:
        CNtlSLEventGenerator.CameraFree()
    else:
        CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_FREE)

def OnWorldChange(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    eEditMode = GetEditModeType()

    if eEditMode != EDIT_MODE_THIRD_CAMERA:
        AfxMessageBox("Current mode is not third camera !!!")
        return

    dlg: "CViewControlDlg" = None
    dlg.m_eType = EWORLD_CHANGE
    dlg.DoModal()

def OnAvatrRaceClassGender(self) -> None:
    eEditMode = GetEditModeType()

    if eEditMode != EDIT_MODE_THIRD_CAMERA:
        AfxMessageBox("Current mode is not third camera !!!")
        return

    dlg: "CViewControlDlg" = None
    dlg.m_eType = EAVATAR_RACE
    dlg.DoModal()

def OnAvatarTeleport(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    eEditMode = GetEditModeType()

    if eEditMode != EDIT_MODE_THIRD_CAMERA:
        AfxMessageBox("Current mode is not third camera !!!")
        return

    dlg: "CViewControlDlg" = None
    dlg.m_eType = EAVATAR_TELEPORT
    dlg.DoModal()

def OnAvatarSpeed(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    eEditMode = GetEditModeType()

    if eEditMode != EDIT_MODE_THIRD_CAMERA:
        AfxMessageBox("Current mode is not third camera !!!")
        return

    dlg: "CViewControlDlg" = None
    dlg.m_eType = EAVATAR_SPEED
    dlg.DoModal()

def OnOptionSound(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    dlgSoundOption: "CSoundOption" = None
    dlgSoundOption.DoModal()

def SetDirectionProperty(self, pController) -> None:
    if not m_pDirectionController:
        return

    if m_pDirectionController.GetSafeHwnd() == 0:
        m_pDirectionController.Create(_T("STATIC"), None, WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS, CRect(0, 0, 0, 0), self, 0)

    m_pDirectionController.SetProperty(pController)
    m_hostProperties.Attach( m_pDirectionController )

def SetDirectionProperty(self, byNodeType, pNode) -> None:
    match byNodeType:
        case CNtlSLCENode::
            E_CE_EFFECT:
                pass  # TODO(snake): port the rest of this
            if not m_pDirectionPropEffect:
                break

            if m_pDirectionPropEffect.GetSafeHwnd() == 0:
                m_pDirectionPropEffect.Create(_T("STATIC"), None, WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS, CRect(0, 0, 0, 0), self, 0)

            m_pDirectionPropEffect.SetProperty(pNode)
            m_hostProperties.Attach( m_pDirectionPropEffect )
            break
        case CNtlSLCENode::
            E_CE_SOUND:
                pass  # TODO(snake): port the rest of this
            if not m_pDirectionPropSound:
                break

            if m_pDirectionPropSound.GetSafeHwnd() == 0:
                m_pDirectionPropSound.Create(_T("STATIC"), None, WS_CHILD|WS_CLIPCHILDREN|WS_CLIPSIBLINGS, CRect(0, 0, 0, 0), self, 0)

            m_pDirectionPropSound.SetProperty(pNode)
            m_hostProperties.Attach( m_pDirectionPropSound )
            break
        case CNtlSLCENode::
            E_CE_JUDGE:
                pass  # TODO(snake): port the rest of this
            m_pDirectionPropRefree = m_hostProperties.AttachView(self, RUNTIME_CLASS(CDirectionPropRefreeView))
            m_pDirectionPropRefree.SetProperty(pNode)
            break
        case _:
            NTL_ASSERT(False, "CMainFrame::SetDirectionProperty, Invalid direction item type")
            break
