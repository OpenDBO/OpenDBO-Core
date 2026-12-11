# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ScriptPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/ScriptPane.cpp` (457 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ScriptPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PaneHost import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)

#lua
from NtlLuaState import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)

# DTedit
from MainFrm import *  # noqa: F403 (it is fine)
from ScriptPane import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)
from DirectionPane import *  # noqa: F403 (it is fine)


SCRIPT_PANE_WND_ID = AFX_IDW_PANE_FIRST + 1
OUTPUT_PANE_WND_ID = AFX_IDW_PANE_FIRST + 3

SCRIPT_ACT_BUILD = 0
SCRIPT_ACT_COMPILE = 1

g_byScriptActType = SCRIPT_ACT_BUILD
g_byErrorCount = 0

def LuaErrorHandler(pError) -> None:
    pMainFrame = AfxGetMainWnd()
    pScriptPane = pMainFrame.GetScriptPane()

    if g_byScriptActType == SCRIPT_ACT_BUILD:
        pScriptPane.BuildErrorReport(pError)
    else:
        pScriptPane.CompileErrorReport(pError)

    g_byErrorCount += 1

def Build(self) -> None:
    SetDlgItemText(OUTPUT_PANE_WND_ID, "")
    SetDlgItemText(OUTPUT_PANE_WND_ID, "   === Build Start ===  \r\n")

def BuildSuccess(self) -> None:
    str: "CString" = None
    GetDlgItemText(OUTPUT_PANE_WND_ID, str)

    if not GetNtlDTCinematicManager().IsCinematicPlayPossible():
        str += "\r\n"
        str += " $$$ cinematic play error : avatar positon is far $$$ \r\n"

    str += "\r\n"
    str += " === Build Success ===  \r\n"

    SetDlgItemText(OUTPUT_PANE_WND_ID, str)

def BuildErrorReport(self, pError) -> None:
    str: "CString" = None
    GetDlgItemText(OUTPUT_PANE_WND_ID, str)

    str += "\r\n"
    str += pError
    str += "\r\n"
    str += "\r\n"
    str += " === Build Fail !!! ===  \r\n"

    SetDlgItemText(OUTPUT_PANE_WND_ID, str)

def Compile(self) -> None:
    SetDlgItemText(OUTPUT_PANE_WND_ID, "")
    SetDlgItemText(OUTPUT_PANE_WND_ID, "   === Compile Start ===  \r\n")

def CompileSuccess(self) -> None:
    str: "CString" = None
    GetDlgItemText(OUTPUT_PANE_WND_ID, str)

    str += "\r\n"
    str += " === Compile Success ===  \r\n"

    SetDlgItemText(OUTPUT_PANE_WND_ID, str)

def BuildError(self, byErrorCount) -> None:
    str: "CString" = None
    GetDlgItemText(OUTPUT_PANE_WND_ID, str)

    strCount: "CString" = None
    strCount.Format("%d", byErrorCount)

    str += "\r\n"
    str += " === Build Error : "
    str += strCount
    str += " ==  \r\n"

    SetDlgItemText(OUTPUT_PANE_WND_ID, str)

def CompileErrorReport(self, pError) -> None:
    str: "CString" = None
    GetDlgItemText(OUTPUT_PANE_WND_ID, str)

    str += "\r\n"
    str += "Error : "
    str += pError
    str += "\r\n"
    str += "\r\n"

    SetDlgItemText(OUTPUT_PANE_WND_ID, str)

def CompileError(self, byErrorCount) -> None:
    str: "CString" = None
    GetDlgItemText(OUTPUT_PANE_WND_ID, str)

    strCount: "CString" = None
    strCount.Format("%d", byErrorCount)

    str += "\r\n"
    str += " === Compile Error : "
    str += strCount
    str += " ==  \r\n"

    SetDlgItemText(OUTPUT_PANE_WND_ID, str)



# CScriptPane

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def WindowProc(self, message, wParam, lParam) -> "LRESULT":
        match message:
            case WM_NCPAINT:
                CEdit.WindowProc(message, wParam, lParam)

                rc: "CRect" = None
                GetWindowRect(rc)
                CWindowDC dc(self)
                rc.OffsetRect(-rc.TopLeft())
                clr = .GetSysColor(COLOR_3DSHADOW)
                dc.Draw3dRect(rc, clr, clr)
                return True
            break

        return CEdit.WindowProc(message, wParam, lParam)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_NCPAINT:
            CEdit.WindowProc(message, wParam, lParam)

            rc: "CRect" = None
            GetWindowRect(rc)
            CWindowDC dc(self)
            rc.OffsetRect(-rc.TopLeft())
            clr = .GetSysColor(COLOR_3DSHADOW)
            dc.Draw3dRect(rc, clr, clr)
            return True
    return CEdit.WindowProc(message, wParam, lParam)


def BEGIN_MESSAGE_MAP(CScriptEdit, arg1):

    def ON_WM_CREATE():
        def ON_COMMAND(arg0, OnEditCopy):
            def ON_COMMAND(arg0, OnEditPaste):
                def ON_COMMAND(arg0, OnEditUndo):
                    def ON_COMMAND(arg0, OnEditCut):
                        def END_MESSAGE_MAP():


                            def OnCreate(self, lpCreateStruct) -> "int":
                                if CEdit.OnCreate(lpCreateStruct) == -1:
                                    return -1

                                # TODO:  여기에 특수화된 작성 코드를 추가합니다.

                                m_hAccel = None
                                m_hAccel = .LoadAccelerators(AfxGetInstanceHandle(), ATL_MAKEINTRESOURCE(IDR_MAINFRAME))

                                return 0

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message >= WM_KEYFIRST and pMsg.message <= WM_KEYLAST:
        if m_hAccel:
            .TranslateAccelerator(m_hWnd, m_hAccel, pMsg)

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    return CEdit.PreTranslateMessage(pMsg)

def OnEditCopy(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    Copy()

def OnEditPaste(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    Paste()

def OnEditUndo(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    Undo()

def OnEditCut(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    Cut()

#///////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_CREATE():
            def ON_COMMAND(arg0, arg1):
                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                    def ON_COMMAND(arg0, arg1):
                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                    def END_MESSAGE_MAP():


                                                        # CScriptPane 메시지 처리기입니다.

                                                        def Create(self, lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext) -> "BOOL":
                                                            # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

                                                            return CWnd.Create(lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext)

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    CSize sz(0)

    if m_wndToolBar.GetSafeHwnd():
        sz.cy = LayoutPaneToolBar(m_wndToolBar, cx)

    if m_wndEdit.GetSafeHwnd():
        m_wndEdit.MoveWindow(5, sz.cy, cx/2-5, cy - sz.cy-5)

    if m_wndOutEdit.GetSafeHwnd():
        m_wndOutEdit.MoveWindow(cx/2+5, sz.cy, cx-10, cy - sz.cy-5)

def OnCreate(self, lpCreateStruct) -> "int":
    if CWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    # TODO:  여기에 특수화된 작성 코드를 추가합니다.

    VERIFY(CreatePaneToolBar(m_wndToolBar, self, IDR_SCRIPT_PANE_TOOLBAR))
    m_wndToolBar.SetToolBarBtnText(0)
    m_wndToolBar.SetToolBarBtnText(1)
    m_wndToolBar.SetToolBarBtnText(2)
    m_wndToolBar.SetToolBarBtnText(3)
    m_wndToolBar.SetToolBarBtnText(4)

    m_wndEdit.Create(WS_CLIPCHILDREN | WS_CLIPSIBLINGS | WS_VISIBLE | ES_AUTOHSCROLL | ES_AUTOVSCROLL | ES_MULTILINE, CRect(0, 0,200, 120), self, SCRIPT_PANE_WND_ID)
    m_wndEdit.ModifyStyleEx(0, WS_EX_STATICEDGE)

    m_wndOutEdit.Create(WS_CLIPCHILDREN | WS_CLIPSIBLINGS | WS_VISIBLE | ES_READONLY | ES_AUTOHSCROLL | ES_AUTOVSCROLL | ES_MULTILINE, CRect(0, 0,200, 120), self, OUTPUT_PANE_WND_ID)
    m_wndOutEdit.ModifyStyleEx(0, WS_EX_STATICEDGE)

    LinkLuaErrorHandler()

    return 0

def LinkLuaErrorHandler(self) -> None:
    # the pane is made with the frame, before the application opens the lua state: the frame links it again after
    pLuaState = GetLuaState()
    if pLuaState:
        pLuaState.LinkErrorHandler(LuaErrorHandler)

def OnScriptPaneBuild(self) -> None:
    str: "CString" = None
    GetDlgItemText(SCRIPT_PANE_WND_ID, str)

    if str.IsEmpty():
        AfxMessageBox("script command is empty !!!")
        return

    g_byScriptActType = SCRIPT_ACT_BUILD

    pLuaState = GetLuaState()

    Build()

    pMainFrame = AfxGetMainWnd()
    if pMainFrame.GetDirectionPane().GetSafeHwnd():
        pMainFrame.GetDirectionPane().OnStop()

    # lua run
    pLuaState.RunString(str.GetBuffer(str.GetLength()))

    if g_byErrorCount > 0:
        BuildError(g_byErrorCount)
    else:
        BuildSuccess()

    g_byErrorCount = 0

def OnUpdateScriptPaneBuild(self, pCmdUI) -> None:
    pCmdUI.Enable(True)

def OnScriptPaneBuildStop(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdateScriptPaneBuildStop(self, pCmdUI) -> None:
    pCmdUI.Enable(True)

def OnScriptPaneCopy(self) -> None:
    m_wndEdit.Copy()

def OnUpdateScriptPaneCopy(self, pCmdUI) -> None:
    pCmdUI.Enable(True)

def OnScriptPanePaste(self) -> None:
    m_wndEdit.Paste()

def OnUpdateScriptPanePaste(self, pCmdUI) -> None:
    pCmdUI.Enable(True)


def OnScriptPaneCompileAll(self) -> None:
    g_byScriptActType = SCRIPT_ACT_COMPILE

    str: "CString" = None
    GetDlgItemText(SCRIPT_PANE_WND_ID, str)

    Compile()

    # lua run
    SLLua_CreateState()

    pLuaState = GetLuaState()
    pLuaState.LinkErrorHandler(LuaErrorHandler)

    SLLua_Compile()

    if g_byErrorCount > 0:
        CompileError(g_byErrorCount)
    else:
        CompileSuccess()

    g_byErrorCount = 0

def OnUpdateScriptPaneCompileAll(self, pCmdUI) -> None:
    pCmdUI.Enable(True)
