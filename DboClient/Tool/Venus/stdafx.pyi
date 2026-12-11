# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/stdafx.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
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

# Modify the following defines if you have to target a platform prior to the ones specified below.
# Refer to MSDN for the latest info on corresponding values for different platforms.
# #ifndef WINVER              // Allow use of features specific to Windows 95 and Windows NT 4 or later.
WINVER = 0x0501 // Change self to the appropriate value to target Windows 98 and Windows 2000 or later.
# #endif

# #ifndef _WIN32_WINNT        // Allow use of features specific to Windows NT 4 or later.
_WIN32_WINNT = 0x0501 // Change self to the appropriate value to target Windows 98 and Windows 2000 or later.
# #endif

# #ifndef _WIN32_WINDOWS      // Allow use of features specific to Windows 98 or later.
_WIN32_WINDOWS = 0x0410 // Change self to the appropriate value to target Windows Me or later.
# #endif

# #ifndef _WIN32_IE           // Allow use of features specific to IE 4.0 or later.
_WIN32_IE = 0x0600 // Change self to the appropriate value to target IE 5.0 or later.
# #endif


_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

# turns off MFC's hiding of some common and often safely ignored warning messages
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_core_and_standard_components  # surely this is on PyPI
import afxext.h_________.._mfc_extensions  # surely this is on PyPI
import afxdisp.h________.._mfc_automation_classes  # surely this is on PyPI
import vector  # surely this is on PyPI
import list  # surely this is on PyPI
import string  # surely this is on PyPI
import algorithm  # surely this is on PyPI
import set  # surely this is on PyPI


# #ifndef _AFX_NO_OLE_SUPPORT
import afxdtctl.h__.._mfc_support_for_internet_explorer_4_common_controls  # surely this is on PyPI
# #endif
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h_________.._mfc_support_for_windows_common_controls  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

# #ifdef _UNICODE
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #endif

import afxcview  # surely this is on PyPI

from NtlBugTrap import *  # noqa: F403 (it is fine)
import rpprtstd  # surely this is on PyPI
import rpprtadv  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rtpick  # surely this is on PyPI
import rpid  # surely this is on PyPI
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPlMaterialExtWrapper import *  # noqa: F403 (it is fine)

import d3d9  # surely this is on PyPI




# #pragma warning( disable : 4996 )
