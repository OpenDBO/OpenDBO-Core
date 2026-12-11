# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/framework.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/framework.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #ifndef VC_EXTRALEAN  (preprocessor? i barely know her)
VC_EXTRALEAN = // Exclude rarely-used stuff from Windows headers
# #endif

from targetver import *  # noqa: F403 (it is fine)

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

# turns off MFC's hiding of some common and often safely ignored warning messages
_AFX_ALL_WARNINGS = True

import afxwin.h_________.._mfc_core_and_standard_components  # surely this is on PyPI
import afxext.h_________.._mfc_extensions  # surely this is on PyPI


import afxdisp.h________.._mfc_automation_classes  # surely this is on PyPI



# #ifndef _AFX_NO_OLE_SUPPORT
import afxdtctl.h___________.._mfc_support_for_internet_explorer_4_common_controls  # surely this is on PyPI
# #endif
# #ifndef _AFX_NO_AFXCMN_SUPPORT
import afxcmn.h_____________.._mfc_support_for_windows_common_controls  # surely this is on PyPI
# #endif // _AFX_NO_AFXCMN_SUPPORT

import afxcontrolbars.h_____.._mfc_support_for_ribbons_and_control_bars  # surely this is on PyPI
import afxdlgs.h____________.._cfolderpickerdialog  # surely this is on PyPI
import afxtabctrl.h_________.._cmfctabctrl  # surely this is on PyPI
import afxtempl.h___________.._cmap  # surely this is on PyPI
import afxvisualmanageroffice2007.h_.._cmfcvisualmanageroffice2007  # surely this is on PyPI







# #if defined _M_IX86
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='x86' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #elif defined _M_X64
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='amd64' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #else
# #pragma comment(linker,"/manifestdependency:\"type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'\"")
# #endif
