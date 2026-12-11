# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/stdafx.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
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

# #ifndef WINVER
WINVER = 0x0501
# #endif

# #ifndef _WIN32_WINNT
_WIN32_WINNT = 0x0501
# #endif

# #ifndef _WIN32_WINDOWS
_WIN32_WINDOWS = 0x0501
# #endif

# #ifndef _WIN32_IE
_WIN32_IE = 0x0501
# #endif

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

# turns off MFC's hiding of some common and often safely ignored warning messages
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_core_and_standard_components  # surely this is on PyPI
import afxext.h_________.._mfc_extensions  # surely this is on PyPI


import afxdisp.h________.._mfc_automation_classes  # surely this is on PyPI



# #ifndef _AFX_NO_OLE_SUPPORT
import afxdtctl.h__.._mfc_support_for_internet_explorer_4_common_controls  # surely this is on PyPI
# #endif
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h_________.._mfc_support_for_windows_common_controls  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

# before windowsx.h, whose SelectFont macro breaks them
import afxcontrolbars.h__.._mfc_feature_pack__docking_panes__toolbars__property_grid  # surely this is on PyPI
from ResizeFormView import *  # noqa: F403 (it is fine)
from PropertyGridItems import *  # noqa: F403 (it is fine)

import windowsx  # surely this is on PyPI
import winuser  # surely this is on PyPI
import zmouse  # surely this is on PyPI
import winsock2  # surely this is on PyPI
import d3d9types  # surely this is on PyPI

import list  # surely this is on PyPI
import map  # surely this is on PyPI
import string  # surely this is on PyPI

from precomp_ntlplatform import *  # noqa: F403 (it is fine)

# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'\"")
