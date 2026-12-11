# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/InputBox.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/InputBox.cpp` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# @version $Id: CInputBox.c,v 0.1 2006/03/31 02:26:00 legolas558 Exp $
#
# File:		CInputBoxTest.c
# Content:		main source code for CInputBox class
# Notes:		compiles with C/C++ language rules depending on the
# Inputbox.h macro definitions
#
# Copyright(c) 2006 by legolas558
#
# https://sourceforge.net/projects/cinputbox
#
# This software is released under a BSD license. See LICENSE.TXT
# You must accept the license before using this software.
#
# *************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from inputbox import *  # noqa: F403 (it is fine)

CIB_CLASS_NAME = "CInputBox558"
CIB_SPAN = 10
CIB_LEFT_OFFSET = 6
CIB_TOP_OFFSET = 4
CIB_WIDTH = 300
CIB_HEIGHT = 130
CIB_BTN_WIDTH = 60
CIB_BTN_HEIGHT = 20

def CIB_WndProc(hWnd, msg, wParam, lParam) -> "LRESULT CALLBACK":
    _this: "CInputBox" = None
    _this = GetWindowLongPtr(hWnd, GWLP_USERDATA)

    match msg:
        case WM_CREATE:
            _this = (lParam).lpCreateParams
        SetWindowLongPtr(hWnd, GWLP_USERDATA, _this)
        CIB_DEREF(_this, create(DCIB_OBJhWnd))
        break
        case WM_COMMAND:
            match LOWORD(wParam):
                case IDOK:
                    CIB_DEREF(_this, submit(DCIB_OBJ1(_this)))
                case IDCANCEL:
                    CIB_DEREF(_this, close(DCIB_OBJ1(_this)))
                break
        break
        case WM_CLOSE:
            CIB_DEREF(_this, hide(DCIB_OBJ1(_this)))
        return 0
        case WM_DESTROY:
            CIB_DEREF(_this, destroy(DCIB_OBJ1(_this)))
        break
    return (DefWindowProc (hWnd, msg, wParam, lParam))

def CIB_CONSTRUCTOR(hInst) -> "CIB_DECL":
    wndInputBox: "WNDCLASSEX" = None
    rect: "RECT" = None

    memset(self, 0, len(wndInputBox))

    self.hThisInstance = hInst

    wndInputBox.cbSize = len(wndInputBox)
    wndInputBox.lpszClassName = CIB_CLASS_NAME
    wndInputBox.style = CS_HREDRAW | CS_VREDRAW
    wndInputBox.lpfnWndProc = CIB_WndProc
    wndInputBox.lpszMenuName = None
    wndInputBox.hIconSm = None
    wndInputBox.cbClsExtra = 0
    wndInputBox.cbWndExtra = 0
    wndInputBox.hInstance = hInst
    wndInputBox.hIcon = LoadIcon(None, IDI_WINLOGO)
    wndInputBox.hCursor = LoadCursor(None, IDC_ARROW)
    wndInputBox.hbrBackground = (COLOR_WINDOW)

    RegisterClassEx(wndInputBox)

    if self.hwndParent:
        GetWindowRect(self.hwndParent, rect)
    else:
        GetWindowRect(GetDesktopWindow(), rect)

    self.hwndInputBox = CreateWindow( CIB_CLASS_NAME, "", (WS_BORDER | WS_CAPTION), rect.left+(rect.right-rect.left-CIB_WIDTH)/2, rect.top+(rect.bottom-rect.top-CIB_HEIGHT)/2, CIB_WIDTH, CIB_HEIGHT, self.hwndParent, None, self.hThisInstance, self)

def destroy(arg0) -> "void CIB_DECL":
    EnableWindow(self.hwndParent, True)
    SendMessage(self.hwndInputBox, WM_DESTROY, 0, 0)

def CIB_DESTRUCTOR(arg0) -> "CIB_DECL":
    UnregisterClass(CIB_CLASS_NAME, self.hThisInstance)

def submit(arg0) -> "void CIB_DECL":
    self.wInputLength = SendMessage(self.hwndEditBox, EM_LINELENGTH, 0, 0)
    if self.wInputLength:
        *(self.szInputText) = self.wInputMaxLength
        self.wInputLength = SendMessage(self.hwndEditBox, EM_GETLINE, 0, self.szInputText)
    self.szInputText[self.wInputLength] = '\0'
    self.bResult = True

def create(hwndNew) -> "void CIB_DECL":
    myFont: "HFONT" = None
    self.hwndInputBox = hwndNew
    myFont = GetStockObject(DEFAULT_GUI_FONT)

    #	SetWindowPos(hwndInputBox, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE);
    self.hwndQuery = CreateWindow("Static", "", WS_CHILD | WS_VISIBLE, CIB_LEFT_OFFSET, CIB_TOP_OFFSET, CIB_WIDTH-CIB_LEFT_OFFSET*2, CIB_BTN_HEIGHT*2, self.hwndInputBox, None, self.hThisInstance, None)
    self.hwndEditBox = CreateWindow("Edit", "", WS_CHILD | WS_VISIBLE | WS_BORDER | ES_AUTOHSCROLL | ES_LEFT, CIB_LEFT_OFFSET, CIB_TOP_OFFSET + CIB_BTN_HEIGHT*2, CIB_WIDTH-CIB_LEFT_OFFSET*3, CIB_BTN_HEIGHT, self.hwndInputBox, None, self.hThisInstance, None)
    self.hwndOk = CreateWindow("Button", "OK", WS_CHILD | WS_VISIBLE | WS_TABSTOP | BS_PUSHBUTTON, CIB_WIDTH/2 - CIB_SPAN*2 - CIB_BTN_WIDTH, CIB_HEIGHT - CIB_TOP_OFFSET*4 - CIB_BTN_HEIGHT*2, CIB_BTN_WIDTH, CIB_BTN_HEIGHT, self.hwndInputBox, IDOK, self.hThisInstance, None)
    self.hwndCancel = CreateWindow("Button", "Cancel", WS_CHILD | WS_VISIBLE | WS_TABSTOP | BS_PUSHBUTTON, CIB_WIDTH/2 + CIB_SPAN, CIB_HEIGHT - CIB_TOP_OFFSET*4 - CIB_BTN_HEIGHT*2, CIB_BTN_WIDTH, CIB_BTN_HEIGHT, self.hwndInputBox, IDCANCEL, self.hThisInstance, None)

    #	SendMessage(this->hwndInputBox,WM_SETFONT,(WPARAM)myFont,FALSE);
    SendMessage(self.hwndQuery,WM_SETFONT,myFont,False)
    SendMessage(self.hwndEditBox,WM_SETFONT,myFont,False)
    SendMessage(self.hwndOk,WM_SETFONT,myFont,False)
    SendMessage(self.hwndCancel,WM_SETFONT,myFont,False)

def close(arg0) -> "void CIB_DECL":
    PostMessage(self.hwndInputBox, WM_CLOSE, 0, 0)

def hide(arg0) -> "void CIB_DECL":
    ShowWindow(self.hwndInputBox, SW_HIDE)

def show(lpszTitle, lpszQuery) -> "void CIB_DECL":
    SetWindowText(self.hwndInputBox, lpszTitle)
    SetWindowText(self.hwndEditBox, self.szInputText)
    SetWindowText(self.hwndQuery, lpszQuery)
    SendMessage(self.hwndEditBox, EM_LIMITTEXT, self.wInputMaxLength, 0)
    SendMessage(self.hwndEditBox, EM_SETSEL, 0, -1)
    SetFocus(self.hwndEditBox)
    ShowWindow(self.hwndInputBox, SW_NORMAL)

def ShowInputBox(hwndParentWindow, lpszTitle, lpszQuery, szResult, wMax) -> "int CIB_DECL":
    msg: "MSG" = None
    bRet: "BOOL" = None
    self.hwndParent = hwndParentWindow
    self.szInputText = szResult
    self.wInputMaxLength = wMax

    self.bResult = False

    #	EnableWindow(hwndParent, false);

    CIB_DEREF(self, show(DCIB_OBJlpszTitle, lpszQuery))

    while (bRet = GetMessage( msg, None, 0, 0 )) != 0:
        if msg.message==WM_KEYDOWN:
            match msg.wParam:
                case VK_RETURN:
                    CIB_DEREF(self, submit(DCIB_OBJ1(self)))
                case VK_ESCAPE:
                    CIB_DEREF(self, close(DCIB_OBJ1(self)))
                break
                case _:
                    TranslateMessage(msg)
                break
        else:
            #		if (!IsDialogMessage(hwndInputBox, &msg)) {
            TranslateMessage(msg)
        #		}
        DispatchMessage(msg)
        if msg.message == WM_CLOSE:
            break

    #	EnableWindow(hwndParent, true);

    return self.bResult
