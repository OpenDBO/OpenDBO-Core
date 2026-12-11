# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusFrame.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusFrame.cpp` (615 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# VenusFrame.cpp : CVenusFrame 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)

from VenusFrame import *  # noqa: F403 (it is fine)

from StatusBarDialog import *  # noqa: F403 (it is fine)
from OptionDialog import *  # noqa: F403 (it is fine)
from LightDialog import *  # noqa: F403 (it is fine)
from ProgressDialog import *  # noqa: F403 (it is fine)
from PostEffectDialog import *  # noqa: F403 (it is fine)

from VenusConfig import *  # noqa: F403 (it is fine)

from EffectEditLayer import *  # noqa: F403 (it is fine)
from TextureLayer import *  # noqa: F403 (it is fine)
from MeshLayer import *  # noqa: F403 (it is fine)
from PathLayer import *  # noqa: F403 (it is fine)
from EventLayer import *  # noqa: F403 (it is fine)

from InstanceEffectDialog import *  # noqa: F403 (it is fine)

from ..venuspropertycontainer import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from StringManager import *  # noqa: F403 (it is fine)


from VenusFramework import *  # noqa: F403 (it is fine)
from ..venusframe import *  # noqa: F403 (it is fine)

from Splash import *  # noqa: F403 (it is fine)
from VenusCamera import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CVenusFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_WM_CLOSE():
                def ON_COMMAND(arg0, arg1):
                    def ON_UPDATE_COMMAND_UI(arg0, arg1):
                        #	ON_COMMAND(ID_FILE_NEW, OnFileNew)
                        #	ON_COMMAND(ID_FILE_OPEN, OnFileOpen)
                        #	ON_COMMAND(ID_FILE_SAVE, OnFileSave)
                        #	ON_COMMAND(ID_FILE_SAVE_AS, OnFileSaveAs)
                        def ON_COMMAND(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                            def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                    def ON_COMMAND(arg0, arg1):
                                                        def ON_COMMAND(arg0, arg1):
                                                            def ON_COMMAND(arg0, arg1):
                                                                def ON_COMMAND(arg0, arg1):
                                                                    def ON_COMMAND(arg0, arg1):
                                                                        def ON_COMMAND(arg0, arg1):
                                                                            def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                                def ON_COMMAND(arg0, arg1):
                                                                                    def ON_COMMAND(arg0, OnFileEffectMerge):
                                                                                        def ON_COMMAND(arg0, OnViewPostEffect):
                                                                                            def ON_COMMAND(arg0, OnViewBlurfilter):
                                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewBlurfilter):
                                                                                                    def ON_COMMAND(arg0, OnViewFramefix):
                                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewFramefix):
                                                                                                            def ON_COMMAND(arg0, OnViewBoundingSphere):
                                                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewBoundingSphere):
                                                                                                                    def ON_COMMAND(arg0, OnToolGenarateBoundingSphereAll):
                                                                                                                        def END_MESSAGE_MAP():

                                                                                                                            static UINT indicators[] =
    ID_SEPARATOR,  # 상태 줄 표시기
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,


# CVenusFrame 생성/소멸

def __init__(self):
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 멤버 초기화 코드를 추가합니다.

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("Failed to create status bar\n")
        return -1  # 만들지 못했습니다.


    # Insert
    self.CenterWindow()
    self.ShowWindow(SW_SHOWMAXIMIZED)
    #	this->UpdateWindow();

    InitializeToolbar()

    InitializeEditLayer()

    InitializeStatusbar()

    if not CInstanceEffectDialog.GetInstance().Create(CInstanceEffectDialog.IDD, self):
        TRACE0("Failed to create CInstanceEffectDialog.")
        return -1
    if not COptionDialog.GetInstance().Create(COptionDialog.IDD, self):
        TRACE0("Failed to create COptionDialog.")
        return -1
    if not CEditDialog.GetInstance().Create(CEditDialog.IDD, self):
        TRACE0("Failed to create CEditDialog.")
        return -1
    if not CLightDialog.GetInstance().Create(CLightDialog.IDD, self):
        TRACE0("Failed to create CLightDialog.")
        return -1
    if not CProgressDialog.GetInstance().Create(CProgressDialog.IDD, self):
        TRACE0("Failed to create CProgressDialog.")
        return -1
    if not CPostEffectDialog.GetInstance().Create(CPostEffectDialog.IDD, self):
        TRACE0("Failed to create CLightDialog.")
        return -1

    CSplashWnd.ShowSplashScreen(self, "TOOL\\VenusData\\splash.bmp")

    return 0

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWnd.PreCreateWindow(cs):
        return False
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return True


# CVenusFrame 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)

# #endif //_DEBUG


# CVenusFrame 메시지 처리기

def InitializeEditLayer(self) -> None:
    maptoolbarsize: "CSize" = None

    maptoolbarsize.cx = 320
    pDC = .GetDC(None)

    maptoolbarsize.cy = GetDeviceCaps( pDC, VERTRES) - 240
    .ReleaseDC( None, pDC )

    m_wndEditLayer.Create(self, maptoolbarsize , IDW_PROP_BAR)
    m_wndEditLayer.ShowWindow( SW_HIDE )

    m_wndEditLayer.SetBarStyle( m_wndEditLayer.GetBarStyle() | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC )

    m_wndEditLayer.AddView("EffectEditLayer", RUNTIME_CLASS(CEffectEditLayer))
    m_wndEditLayer.AddView("TextureLayer", RUNTIME_CLASS(CTextureLayer))
    m_wndEditLayer.AddView("MeshLayer", RUNTIME_CLASS(CMeshLayer))
    m_wndEditLayer.AddView("PathLayer", RUNTIME_CLASS(CPathLayer))
    m_wndEditLayer.AddView("EventLayer", RUNTIME_CLASS(CEventLayer))

    # Add map toolbar palette...
    m_wndEditLayer.EnableDocking( CBRS_ALIGN_RIGHT | CBRS_ALIGN_LEFT )  #| CBRS_ALIGN_TOP | CBRS_ALIGN_BOTTOM );


def InitializeStatusbar(self) -> "BOOL":
    if not CStatusBarDialog.GetInstance().Create(CStatusBarDialog.IDD, self):
        TRACE0("Failed to create CStatusbarDialog.")
        return False

    if not m_wndStatusReBar.Create(self, RBS_BANDBORDERS , WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | CBRS_BOTTOM, AFX_IDW_REBAR ) or not m_wndStatusReBar.AddBar(CStatusBarDialog.GetInstance()):
        TRACE0("Failed to create rebar\n")
        return False  # fail to create

    return True

def InitializeToolbar(self) -> "BOOL":
    m_ToolBar.SetBorders(1, 1, 1, 1)
    if not m_ToolBar.Create(self, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_ToolBar.LoadToolBar(IDR_TOOLBAR_DRAW):
        TRACE0("Failed to create toolbar\n")
        return -1  # fail to create
    m_ToolBar.ModifyStyle(0, TBSTYLE_FLAT)

    m_ToolBar.LoadTrueColorToolBar(TOOLBAR_DRAW_BUTTON_WIDTH, IDB_TOOLBAR_DRAW, IDB_TOOLBAR_DRAW_HOT)

    # TODO: Delete these three lines if you don't want the toolbar to
    #  be dockable
    m_ToolBar.EnableDocking(CBRS_ALIGN_ANY)
    EnableDocking(CBRS_ALIGN_ANY)
    DockControlBar(m_ToolBar)

    return True

def ActivateFrame(self, nCmdShow) -> None:
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    bFirsttime = True
    if bFirsttime:
        bFirsttime = False

        viewwndRect: "RECT" = None
        GetActiveView().GetWindowRect(viewwndRect)

        maptoolbarsize: "SIZE" = None
        maptoolbarsize.cx = 300
        maptoolbarsize.cy = viewwndRect.bottom - viewwndRect.top - 114

        m_wndEditLayer.SetFloatingSize( maptoolbarsize )
        DockControlBar(m_wndEditLayer, AFX_IDW_DOCKBAR_RIGHT)
        m_wndEditLayer.ShowWindow(SW_NORMAL)

    CFrameWnd.ActivateFrame(nCmdShow)

def OnClose(self) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if CVenusPropertyContainer.GetInstance().m_bSave:
        if AfxMessageBox(CStringManager.GetInstance().GetString(STRING_SAVE), MB_OKCANCEL) == IDOK:
            OnFileEffectSave()

    CVenusConfig.GetInstance().Save()

    #gMainApp()->DeleteVenus();

    CVenusFramework.GetInstance().Destroy()

    CFrameWnd.OnClose()

def OnViewEffectList(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CInstanceEffectDialog.GetInstance().IsWindowVisible():
        CInstanceEffectDialog.GetInstance().ShowWindow(SW_HIDE)
    else:
        CInstanceEffectDialog.GetInstance().ShowWindow(SW_SHOW)


def OnViewEditDialog(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CEditDialog.GetInstance().IsWindowVisible():
        CEditDialog.GetInstance().ShowWindow(SW_HIDE)
    else:
        CEditDialog.GetInstance().ShowWindow(SW_SHOW)

def OnViewOption(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if COptionDialog.GetInstance().IsWindowVisible():
        COptionDialog.GetInstance().ShowWindow(SW_HIDE)
    else:
        COptionDialog.GetInstance().ShowWindow(SW_SHOW)


def OnViewPostEffect(self) -> None:
    # TODO: Add your command handler code here
    if CPostEffectDialog.GetInstance().IsWindowVisible():
        CPostEffectDialog.GetInstance().ShowWindow(SW_HIDE)
    else:
        CPostEffectDialog.GetInstance().ShowWindow(SW_SHOW)


def OnViewUpdateNews(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().ShowUpdateNews()

def OnUpdateViewUpdateNews(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
def OnUpdateViewEffectList(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    pCmdUI.SetCheck(CInstanceEffectDialog.GetInstance().IsWindowVisible())


def OnViewLight(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CLightDialog.GetInstance().IsWindowVisible():
        CLightDialog.GetInstance().ShowWindow(SW_HIDE)
    else:
        CLightDialog.GetInstance().ShowWindow(SW_SHOW)


def OnEditModeMove(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_nEditMode = CVenusConfig.EDIT_MODE_MOVE
    CEditDialog.GetInstance().Reset()
def OnUpdateEditModeMove(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_nEditMode == CVenusConfig.EDIT_MODE_MOVE)

def OnEditModeRotate(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_nEditMode = CVenusConfig.EDIT_MODE_ROTATE
    CEditDialog.GetInstance().Reset()
def OnUpdateEditModeRotate(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_nEditMode == CVenusConfig.EDIT_MODE_ROTATE)

def OnEditModeScale(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_nEditMode = CVenusConfig.EDIT_MODE_SCALE
    CEditDialog.GetInstance().Reset()
def OnUpdateEditModeScale(self, pCmdUI) -> None:
    # TODO: 여기에 명령 업데이트 UI 처리기 코드를 추가합니다.
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_nEditMode == CVenusConfig.EDIT_MODE_SCALE)

def OnFileEffectNew(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CVenusPropertyContainer.GetInstance().m_bSave:
        if AfxMessageBox(CStringManager.GetInstance().GetString(STRING_SAVE), MB_OKCANCEL) == IDOK:
            OnFileEffectSave()

    CVenusConfig.GetInstance().m_strFileName = ""
    CVenusConfig.GetInstance().m_strPathName = ""

    CVenusVisualManager.GetInstance().Clear()
    CVenusPropertyContainer.GetInstance().Clear()

    CVenusPlayerEventManager.GetInstance().DeleteEffectEntity()

    #CVenusPropertyContainer::GetInstance().Create();
    #CVenusVisualManager::GetInstance().Create();

    CVenusPropertyContainer.GetInstance().m_bSave = False

    pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
    pView.RebuildResourceEffect()

    pPathView = gGetEditLayer(EDIT_LAYER_PATH)
    pPathView.RebuildSplinePath()

    # Event layer 에서 사용하고 있는 이펙트의 리스가 달라 지므로 갱신을 해 줘야 한다.
    pEventView = gGetEditLayer(EDIT_LAYER_EVENT)
    pEventView.ResetProperties()

    strTitleName: "CString" = None
    strTitleName.Format( "%s [ %s ]", CVenusConfig.GetInstance().m_strAppName, "Noname")
    SetWindowText(strTitleName)

def OnFileEffectOpen(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    OnFileEffectNew()

    OnFileEffectMerge()


def OnFileEffectMerge(self) -> None:
    # TODO: Add your command handler code here
    strFilter: "CString" = None
    strFilter.Format("%s File(*.%s)|*.%s\0", EFFECT_FILE_EXE, EFFECT_FILE_EXE, EFFECT_FILE_EXE)

    CFileDialog dlg(True, None, "Venus", OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, strFilter)
    if dlg.DoModal() == IDOK:
        SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

        strExtName: "CString" = None
        strExtName.Format(".%s", EFFECT_FILE_EXE)

        CVenusConfig.GetInstance().m_strPathName = dlg.GetPathName()
        CVenusConfig.GetInstance().m_strFileName = dlg.GetFileName()

        if CVenusConfig.GetInstance().m_strPathName.Find(strExtName) < 0:
            CVenusConfig.GetInstance().m_strPathName += strExtName

        if CVenusPropertyContainer.GetInstance().Load(CVenusConfig.GetInstance().m_strPathName.GetBuffer(0)):
            pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
            pView.RebuildResourceEffect()

            pPathView = gGetEditLayer(EDIT_LAYER_PATH)
            pPathView.RebuildSplinePath()

            # Event layer 에서 사용하고 있는 이펙트의 리스가 달라 지므로 갱신을 해 줘야 한다.
            pEventView = gGetEditLayer(EDIT_LAYER_EVENT)
            pEventView.ResetProperties()


            CVenusConfig.GetInstance().m_strFileName = dlg.GetFileName()
            if CVenusConfig.GetInstance().m_strFileName.Find(strExtName) < 0:
                CVenusConfig.GetInstance().m_strFileName += strExtName

            strTitleName: "CString" = None
            strTitleName.Format( "%s [ %s ]", CVenusConfig.GetInstance().m_strAppName, CVenusConfig.GetInstance().m_strFileName)
            SetWindowText(strTitleName)
    SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

def OnFileEffectSave(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CVenusConfig.GetInstance().m_strFileName.GetLength() <= 0:
        OnFileEffectSaveAs()
        return
    if CVenusConfig.GetInstance().m_strPathName.GetLength() > 0:
        CProgressDialog.GetInstance().Start(CVenusConfig.GetInstance().m_strFileName.GetBuffer(), 1000)
        CVenusPropertyContainer.GetInstance().Save(CVenusConfig.GetInstance().m_strPathName.GetBuffer(0))

def OnFileEffectSaveAs(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    strFileName = CVenusConfig.GetInstance().m_strFileName
    if strFileName.GetLength() <= 0:
        strFileName = "Venus"

    strFilter: "CString" = None
    strFilter.Format("%s File(*.%s)|*.%s\0", EFFECT_FILE_EXE, EFFECT_FILE_EXE, EFFECT_FILE_EXE)

    CFileDialog dlg(False, None, strFileName, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, strFilter)
    if dlg.DoModal() == IDOK:
        SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

        strExtName: "CString" = None
        strExtName.Format(".%s", EFFECT_FILE_EXE)

        CVenusConfig.GetInstance().m_strPathName = dlg.GetPathName()
        if CVenusConfig.GetInstance().m_strPathName.Find(strExtName) < 0:
            CVenusConfig.GetInstance().m_strPathName += strExtName

        CProgressDialog.GetInstance().Start(dlg.GetFileName().GetBuffer(0), 1000)
        if CVenusPropertyContainer.GetInstance().Save(CVenusConfig.GetInstance().m_strPathName.GetBuffer(0)):
            CVenusConfig.GetInstance().m_strFileName = dlg.GetFileName()
            if CVenusConfig.GetInstance().m_strFileName.Find(strExtName) < 0:
                CVenusConfig.GetInstance().m_strFileName += strExtName

            strTitleName: "CString" = None
            strTitleName.Format( "%s [ %s ]", CVenusConfig.GetInstance().m_strAppName, CVenusConfig.GetInstance().m_strFileName)
            SetWindowText(strTitleName)
    SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

def OnViewBlurfilter(self) -> None:
    byFilters = CVenusCamera.GetInstance().GetPostEffectFilters()
    if byFilters == POST_EFFECT_FILTER_NONE:
        CVenusCamera.GetInstance().SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    else:
        CVenusCamera.GetInstance().SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

def OnUpdateViewBlurfilter(self, pCmdUI) -> None:
    byFilters = CVenusCamera.GetInstance().GetPostEffectFilters()
    if byFilters == POST_EFFECT_FILTER_NONE:
        pCmdUI.SetCheck(False)
    else:
        pCmdUI.SetCheck(True)


def OnViewFramefix(self) -> None:
    bFrameFixEnable = CVenusFramework.GetInstance().GetFrameFix()
    CVenusFramework.GetInstance().SetFrameFix(not bFrameFixEnable)

def OnUpdateViewFramefix(self, pCmdUI) -> None:
    pCmdUI.SetCheck(CVenusFramework.GetInstance().GetFrameFix())

def OnViewBoundingSphere(self) -> None:
    bEnable = CVenusConfig.GetInstance().m_bRenderBoundingSphere
    CVenusConfig.GetInstance().m_bRenderBoundingSphere = not bEnable

def OnUpdateViewBoundingSphere(self, pCmdUI) -> None:
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_bRenderBoundingSphere)

def OnToolGenarateBoundingSphereAll(self) -> None:
    CVenusVisualManager.GetInstance().OnGenerateBoundingBoxAll()
