# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/stdafx.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : include file for standard system include files,
# or project specific include files that are used frequently,
# but are changed infrequently

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef WINVER                // Allow use of features specific to Windows 95 and Windows NT 4 or later.  (preprocessor? i barely know her)
WINVER = 0x0501 // Change self to the appropriate value to target Windows 98 and Windows 2000 or later.
# #endif
# #ifndef _WIN32_WINNT        // Allow use of features specific to Windows NT 4 or later.
_WIN32_WINNT = 0x0501 // Change self to the appropriate value to target Windows 98 and Windows 2000 or later.
# #endif
# #ifndef _WIN32_WINDOWS        // Allow use of features specific to Windows 98 or later.
_WIN32_WINDOWS = 0x0501 // Change self to the appropriate value to target Windows Me or later.
# #endif
# #ifndef _WIN32_IE            // Allow use of features specific to IE 4.0 or later.
_WIN32_IE = 0x0501 // Change self to the appropriate value to target IE 5.0 or later.
# #endif

# #ifndef _SECURE_ATL
_SECURE_ATL = 1
# #endif

# #ifndef VC_EXTRALEAN
VC_EXTRALEAN = // Exclude rarely-used stuff from Windows headers
# #endif

# Modify the following defines if you have to target a platform prior to the ones specified below.
# Refer to MSDN for the latest info on corresponding values for different platforms.
# #ifndef WINVER              // Allow use of features specific to Windows 95 and Windows NT 4 or later.
WINVER = 0x0400 // Change self to the appropriate value to target Windows 98 and Windows 2000 or later.
# #endif

# #ifndef _WIN32_WINNT        // Allow use of features specific to Windows NT 4 or later.
_WIN32_WINNT = 0x0400 // Change self to the appropriate value to target Windows 98 and Windows 2000 or later.
# #endif

# #ifndef _WIN32_WINDOWS      // Allow use of features specific to Windows 98 or later.
_WIN32_WINDOWS = 0x0410 // Change self to the appropriate value to target Windows Me or later.
# #endif

# #ifndef _WIN32_IE           // Allow use of features specific to IE 4.0 or later.
_WIN32_IE = 0x0400 // Change self to the appropriate value to target IE 5.0 or later.
# #endif

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

# turns off MFC's hiding of some common and often safely ignored warning messages
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_core_and_standard_components  # surely this is on PyPI
import afxext.h_________.._mfc_extensions  # surely this is on PyPI

# #ifndef _AFX_NO_OLE_SUPPORT
import afxdtctl.h__.._mfc_support_for_internet_explorer_4_common_controls  # surely this is on PyPI
# #endif
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h_________.._mfc_support_for_windows_common_controls  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

# before windowsx.h, whose SelectFont macro breaks them
import afxcontrolbars.h__.._mfc_feature_pack__docking_panes__toolbars__property_grid  # surely this is on PyPI
from ResizeFormView import *  # noqa: F403 (it is fine)

import d3d9types  # surely this is on PyPI

from precomp_ntlplatform import *  # noqa: F403 (it is fine)

import windowsx  # surely this is on PyPI
import winuser  # surely this is on PyPI
import zmouse  # surely this is on PyPI
import winsock2  # surely this is on PyPI

import list  # surely this is on PyPI
import map  # surely this is on PyPI
import string  # surely this is on PyPI

CRTDBG_MAP_ALLOC = True
import crtdbg  # surely this is on PyPI

# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'\"")
