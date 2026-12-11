# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/OutputPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/OutputPane.cpp` (176 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# OutputPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from OutputPane import *  # noqa: F403 (it is fine)


OUTPUT_PANE_WND_ID = AFX_IDW_PANE_FIRST + 2

# COutputPane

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
        return CEdit.WindowProc(message, wParam, lParam)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# void COutputPane::Build()
# {
# SetDlgItemText(OUTPUT_PANE_WND_ID, "");
# SetDlgItemText(OUTPUT_PANE_WND_ID, "   === Build Start ===  \r\n");
# }
#
# void COutputPane::BuildSuccess()
# {
# CString str;
# GetDlgItemText(OUTPUT_PANE_WND_ID, str);
#
# str += "\r\n";
# str += " === Build Success ===  \r\n";
#
# SetDlgItemText(OUTPUT_PANE_WND_ID, str);
# }
#
# void COutputPane::BuildErrorReport(const char *pError)
# {
# CString str;
# GetDlgItemText(OUTPUT_PANE_WND_ID, str);
#
# str += "\r\n";
# str += pError;
# str += "\r\n";
# str += "\r\n";
# str += " === Build Fail !!! ===  \r\n";
#
# SetDlgItemText(OUTPUT_PANE_WND_ID, str);
# }
#
# void COutputPane::Compile()
# {
# SetDlgItemText(OUTPUT_PANE_WND_ID, "");
# SetDlgItemText(OUTPUT_PANE_WND_ID, "   === Compile Start ===  \r\n");
# }
#
# void COutputPane::CompileSuccess()
# {
# CString str;
# GetDlgItemText(OUTPUT_PANE_WND_ID, str);
#
# str += "\r\n";
# str += " === Compile Success ===  \r\n";
#
# SetDlgItemText(OUTPUT_PANE_WND_ID, str);
# }
#
# void COutputPane::BuildError(BYTE byErrorCount)
# {
# CString str;
# GetDlgItemText(OUTPUT_PANE_WND_ID, str);
#
# CString strCount;
# strCount.Format("%d", byErrorCount);
#
# str += "\r\n";
# str += " === Build Error : ";
# str += strCount;
# str += " ==  \r\n";
#
# SetDlgItemText(OUTPUT_PANE_WND_ID, str);
# }
#
# void COutputPane::CompileErrorReport(const char *pError)
# {
# CString str;
# GetDlgItemText(OUTPUT_PANE_WND_ID, str);
#
# str += "\r\n";
# str += "Error : ";
# str += pError;
# str += "\r\n";
# str += "\r\n";
#
# SetDlgItemText(OUTPUT_PANE_WND_ID, str);
# }
#
# void COutputPane::CompileError(BYTE byErrorCount)
# {
# CString str;
# GetDlgItemText(OUTPUT_PANE_WND_ID, str);
#
# CString strCount;
# strCount.Format("%d", byErrorCount);
#
# str += "\r\n";
# str += " === Compile Error : ";
# str += strCount;
# str += " ==  \r\n";
#
# SetDlgItemText(OUTPUT_PANE_WND_ID, str);
# }
#

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():


                # COutputPane 메시지 처리기입니다.


                def OnCreate(self, lpCreateStruct) -> "int":
                    if CWnd.OnCreate(lpCreateStruct) == -1:
                        return -1

                    # TODO:  여기에 특수화된 작성 코드를 추가합니다.

                    m_wndEdit.Create(WS_CLIPCHILDREN | WS_CLIPSIBLINGS | WS_VISIBLE | ES_READONLY | ES_AUTOHSCROLL | ES_AUTOVSCROLL | ES_MULTILINE, CRect(0, 0,200, 120), self, OUTPUT_PANE_WND_ID)
                    m_wndEdit.ModifyStyleEx(0, WS_EX_STATICEDGE)

                    return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    CSize sz(0)

    if m_wndEdit.GetSafeHwnd():
        m_wndEdit.MoveWindow(5, sz.cy+5, cx-10, cy - sz.cy-10)
