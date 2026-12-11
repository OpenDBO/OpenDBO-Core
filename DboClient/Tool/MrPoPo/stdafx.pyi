# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/stdafx.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : include file for standard system include files,
# or project specific include files that are used frequently,
# but are changed infrequently

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef _SECURE_ATL  (preprocessor? i barely know her)
_SECURE_ATL = 1
# #endif

# #ifndef VC_EXTRALEAN
VC_EXTRALEAN = // Exclude rarely-used stuff from Windows headers
# #endif

# the latest Windows the SDK targets
import sdkddkver  # surely this is on PyPI

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

# turns off MFC's hiding of some common and often safely ignored warning messages
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_core_and_standard_components  # surely this is on PyPI
import afxext.h_________.._mfc_extensions  # surely this is on PyPI
import afxcview.h_______.._mfc_edit_view__log_view_  # surely this is on PyPI

import afxdisp.h________.._mfc_automation_classes  # surely this is on PyPI

# #ifndef _AFX_NO_OLE_SUPPORT
import afxdtctl.h__.._mfc_support_for_internet_explorer_4_common_controls  # surely this is on PyPI
# #endif
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h_________.._mfc_support_for_windows_common_controls  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

import afxsock.h________.._mfc_socket_extensions  # surely this is on PyPI

import afxpropertygridctrl.h____.._mfc_property_grid__config_view_  # surely this is on PyPI

# #ifdef _UNICODE
# #if defined _M_IX86
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='x86' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #elif defined _M_IA64
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='ia64' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #elif defined _M_X64
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='amd64' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #else
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #endif
# #endif
