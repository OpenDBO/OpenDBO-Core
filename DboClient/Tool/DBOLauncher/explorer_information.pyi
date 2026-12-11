# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/explorer_information.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/explorer_information.h` (514 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# 컴퓨터에서 Microsoft Visual C++를 사용하여 생성한 IDispatch 래퍼 클래스입니다.

# 참고: 이 파일의 내용을 수정하지 마십시오. Microsoft Visual C++에서
#  이 클래스를 다시 생성할 때 수정한 내용을 덮어씁니다.

#///////////////////////////////////////////////////////////////////////////
# CExplorer_information 래퍼 클래스입니다.

class CExplorer_information(CWnd):
    # protected:  (we are all consenting adults here)
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def GetClsid(self) -> "CLSID const":
        static CLSID const clsid
        = [ 0x8856F961, 0x340A, 0x11D0, [ 0xA9, 0x6B, 0x0, 0xC0, 0x4F, 0xD7, 0x5, 0xA2 ] ]
        return clsid
    def Create(self, lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext=None) -> "BOOL":
        return CreateControl(GetClsid(), lpszWindowName, dwStyle, rect, pParentWnd, nID)

    def Create(self, lpszWindowName, dwStyle, rect, pParentWnd, nID, pPersist=None, bStorage=False, bstrLicKey=None) -> "BOOL":
        return CreateControl(GetClsid(), lpszWindowName, dwStyle, rect, pParentWnd, nID, pPersist, bStorage, bstrLicKey)

    # 특성입니다.
    # public:  (we are all consenting adults here)
    class AnonymousEnum8932(IntEnum):
        CSC_UPDATECOMMANDS = -1
        CSC_NAVIGATEFORWARD = 1
        CSC_NAVIGATEBACK = 2
    class AnonymousEnum2311(IntEnum):
        OLECMDID_OPEN = 1
        OLECMDID_NEW = 2
        OLECMDID_SAVE = 3
        OLECMDID_SAVEAS = 4
        OLECMDID_SAVECOPYAS = 5
        OLECMDID_PRINT = 6
        OLECMDID_PRINTPREVIEW = 7
        OLECMDID_PAGESETUP = 8
        OLECMDID_SPELL = 9
        OLECMDID_PROPERTIES = 10
        OLECMDID_CUT = 11
        OLECMDID_COPY = 12
        OLECMDID_PASTE = 13
        OLECMDID_PASTESPECIAL = 14
        OLECMDID_UNDO = 15
        OLECMDID_REDO = 16
        OLECMDID_SELECTALL = 17
        OLECMDID_CLEARSELECTION = 18
        OLECMDID_ZOOM = 19
        OLECMDID_GETZOOMRANGE = 20
        OLECMDID_UPDATECOMMANDS = 21
        OLECMDID_REFRESH = 22
        OLECMDID_STOP = 23
        OLECMDID_HIDETOOLBARS = 24
        OLECMDID_SETPROGRESSMAX = 25
        OLECMDID_SETPROGRESSPOS = 26
        OLECMDID_SETPROGRESSTEXT = 27
        OLECMDID_SETTITLE = 28
        OLECMDID_SETDOWNLOADSTATE = 29
        OLECMDID_STOPDOWNLOAD = 30
        OLECMDID_ONTOOLBARACTIVATED = 31
        OLECMDID_FIND = 32
        OLECMDID_DELETE = 33
        OLECMDID_HTTPEQUIV = 34
        OLECMDID_HTTPEQUIV_DONE = 35
        OLECMDID_ENABLE_INTERACTION = 36
        OLECMDID_ONUNLOAD = 37
        OLECMDID_PROPERTYBAG2 = 38
        OLECMDID_PREREFRESH = 39
        OLECMDID_SHOWSCRIPTERROR = 40
        OLECMDID_SHOWMESSAGE = 41
        OLECMDID_SHOWFIND = 42
        OLECMDID_SHOWPAGESETUP = 43
        OLECMDID_SHOWPRINT = 44
        OLECMDID_CLOSE = 45
        OLECMDID_ALLOWUILESSSAVEAS = 46
        OLECMDID_DONTDOWNLOADCSS = 47
        OLECMDID_UPDATEPAGESTATUS = 48
        OLECMDID_PRINT2 = 49
        OLECMDID_PRINTPREVIEW2 = 50
        OLECMDID_SETPRINTTEMPLATE = 51
        OLECMDID_GETPRINTTEMPLATE = 52
        OLECMDID_PAGEACTIONBLOCKED = 55
        OLECMDID_PAGEACTIONUIQUERY = 56
        OLECMDID_FOCUSVIEWCONTROLS = 57
        OLECMDID_FOCUSVIEWCONTROLSQUERY = 58
        OLECMDID_SHOWPAGEACTIONMENU = 59
    class AnonymousEnum7166(IntEnum):
        OLECMDF_SUPPORTED = 1
        OLECMDF_ENABLED = 2
        OLECMDF_LATCHED = 4
        OLECMDF_NINCHED = 8
        OLECMDF_INVISIBLE = 16
        OLECMDF_DEFHIDEONCTXTMENU = 32
    class AnonymousEnum6295(IntEnum):
        OLECMDEXECOPT_DODEFAULT = 0
        OLECMDEXECOPT_PROMPTUSER = 1
        OLECMDEXECOPT_DONTPROMPTUSER = 2
        OLECMDEXECOPT_SHOWHELP = 3
    class AnonymousEnum8688(IntEnum):
        READYSTATE_UNINITIALIZED = 0
        READYSTATE_LOADING = 1
        READYSTATE_LOADED = 2
        READYSTATE_INTERACTIVE = 3
        READYSTATE_COMPLETE = 4
    class AnonymousEnum6023(IntEnum):
        secureLockIconUnsecure = 0
        secureLockIconMixed = 1
        secureLockIconSecureUnknownBits = 2
        secureLockIconSecure40Bit = 3
        secureLockIconSecure56Bit = 4
        secureLockIconSecureFortezza = 5
        secureLockIconSecure128Bit = 6
    class AnonymousEnum8169(IntEnum):
        SWC_EXPLORER = 0
        SWC_BROWSER = 1
        SWC_3RDPARTY = 2
        SWC_CALLBACK = 4
    class AnonymousEnum3361(IntEnum):
        SWFO_NEEDDISPATCH = 1
        SWFO_INCLUDEPENDING = 2
        SWFO_COOKIEPASSED = 4


    # 작업입니다.
    # public:  (we are all consenting adults here)

    # IWebBrowser2

    # Functions
    #

    def GoBack(self) -> None:
        InvokeHelper(0x64, DISPATCH_METHOD, VT_EMPTY, None, None)
    def GoForward(self) -> None:
        InvokeHelper(0x65, DISPATCH_METHOD, VT_EMPTY, None, None)
    def GoHome(self) -> None:
        InvokeHelper(0x66, DISPATCH_METHOD, VT_EMPTY, None, None)
    def GoSearch(self) -> None:
        InvokeHelper(0x67, DISPATCH_METHOD, VT_EMPTY, None, None)
    def Navigate(self, URL, Flags, TargetFrameName, PostData, Headers) -> None:
        parms = VTS_BSTR VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT
        InvokeHelper(0x68, DISPATCH_METHOD, VT_EMPTY, None, parms, URL, Flags, TargetFrameName, PostData, Headers)
    def Refresh(self) -> None:
        InvokeHelper(DISPID_REFRESH, DISPATCH_METHOD, VT_EMPTY, None, None)
    def Refresh2(self, Level) -> None:
        parms = VTS_PVARIANT
        InvokeHelper(0x69, DISPATCH_METHOD, VT_EMPTY, None, parms, Level)
    def Stop(self) -> None:
        InvokeHelper(0x6a, DISPATCH_METHOD, VT_EMPTY, None, None)
    def get_Application(self) -> "LPDISPATCH":
        result: "LPDISPATCH" = None
        InvokeHelper(0xc8, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, None)
        return result
    def get_Parent(self) -> "LPDISPATCH":
        result: "LPDISPATCH" = None
        InvokeHelper(0xc9, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, None)
        return result
    def get_Container(self) -> "LPDISPATCH":
        result: "LPDISPATCH" = None
        InvokeHelper(0xca, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, None)
        return result
    def get_Document(self) -> "LPDISPATCH":
        result: "LPDISPATCH" = None
        InvokeHelper(0xcb, DISPATCH_PROPERTYGET, VT_DISPATCH, (void*)&result, None)
        return result
    def get_TopLevelContainer(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0xcc, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def get_Type(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0xcd, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def get_Left(self) -> "long":
        result: "long" = None
        InvokeHelper(0xce, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def put_Left(self, newValue) -> None:
        parms = VTS_I4
        InvokeHelper(0xce, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_Top(self) -> "long":
        result: "long" = None
        InvokeHelper(0xcf, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def put_Top(self, newValue) -> None:
        parms = VTS_I4
        InvokeHelper(0xcf, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_Width(self) -> "long":
        result: "long" = None
        InvokeHelper(0xd0, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def put_Width(self, newValue) -> None:
        parms = VTS_I4
        InvokeHelper(0xd0, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_Height(self) -> "long":
        result: "long" = None
        InvokeHelper(0xd1, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def put_Height(self, newValue) -> None:
        parms = VTS_I4
        InvokeHelper(0xd1, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_LocationName(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0xd2, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def get_LocationURL(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0xd3, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def get_Busy(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0xd4, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def Quit(self) -> None:
        InvokeHelper(0x12c, DISPATCH_METHOD, VT_EMPTY, None, None)
    def ClientToWindow(self, pcx, pcy) -> None:
        parms = VTS_PI4 VTS_PI4
        InvokeHelper(0x12d, DISPATCH_METHOD, VT_EMPTY, None, parms, pcx, pcy)
    def PutProperty(self, Property, vtValue) -> None:
        parms = VTS_BSTR VTS_VARIANT
        InvokeHelper(0x12e, DISPATCH_METHOD, VT_EMPTY, None, parms, Property, vtValue)
    def GetProperty(self, Property) -> "VARIANT":
        result: "VARIANT" = None
        parms = VTS_BSTR
        InvokeHelper(0x12f, DISPATCH_METHOD, VT_VARIANT, (void*)&result, parms, Property)
        return result
    def get_Name(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0x0, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def get_HWND(self) -> "long":
        result: "long" = None
        InvokeHelper(DISPID_HWND, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def get_FullName(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0x190, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def get_Path(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0x191, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def get_Visible(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x192, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_Visible(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x192, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_StatusBar(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x193, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_StatusBar(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x193, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_StatusText(self) -> "CString":
        result: "CString" = None
        InvokeHelper(0x194, DISPATCH_PROPERTYGET, VT_BSTR, (void*)&result, None)
        return result
    def put_StatusText(self, newValue) -> None:
        parms = VTS_BSTR
        InvokeHelper(0x194, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_ToolBar(self) -> "long":
        result: "long" = None
        InvokeHelper(0x195, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def put_ToolBar(self, newValue) -> None:
        parms = VTS_I4
        InvokeHelper(0x195, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_MenuBar(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x196, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_MenuBar(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x196, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_FullScreen(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x197, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_FullScreen(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x197, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def Navigate2(self, URL, Flags, TargetFrameName, PostData, Headers) -> None:
        parms = VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT
        InvokeHelper(0x1f4, DISPATCH_METHOD, VT_EMPTY, None, parms, URL, Flags, TargetFrameName, PostData, Headers)
    def QueryStatusWB(self, cmdID) -> "long":
        result: "long" = None
        parms = VTS_I4
        InvokeHelper(0x1f5, DISPATCH_METHOD, VT_I4, (void*)&result, parms, cmdID)
        return result
    def ExecWB(self, cmdID, cmdexecopt, pvaIn, pvaOut) -> None:
        parms = VTS_I4 VTS_I4 VTS_PVARIANT VTS_PVARIANT
        InvokeHelper(0x1f6, DISPATCH_METHOD, VT_EMPTY, None, parms, cmdID, cmdexecopt, pvaIn, pvaOut)
    def ShowBrowserBar(self, pvaClsid, pvarShow, pvarSize) -> None:
        parms = VTS_PVARIANT VTS_PVARIANT VTS_PVARIANT
        InvokeHelper(0x1f7, DISPATCH_METHOD, VT_EMPTY, None, parms, pvaClsid, pvarShow, pvarSize)
    def get_ReadyState(self) -> "long":
        result: "long" = None
        InvokeHelper(DISPID_READYSTATE, DISPATCH_PROPERTYGET, VT_I4, (void*)&result, None)
        return result
    def get_Offline(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x226, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_Offline(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x226, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_Silent(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x227, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_Silent(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x227, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_RegisterAsBrowser(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x228, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_RegisterAsBrowser(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x228, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_RegisterAsDropTarget(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x229, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_RegisterAsDropTarget(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x229, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_TheaterMode(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x22a, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_TheaterMode(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x22a, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_AddressBar(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x22b, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_AddressBar(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x22b, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)
    def get_Resizable(self) -> "BOOL":
        result: "BOOL" = None
        InvokeHelper(0x22c, DISPATCH_PROPERTYGET, VT_BOOL, (void*)&result, None)
        return result
    def put_Resizable(self, newValue) -> None:
        parms = VTS_BOOL
        InvokeHelper(0x22c, DISPATCH_PROPERTYPUT, VT_EMPTY, None, parms, newValue)

    # Properties
    #
