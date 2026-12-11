# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSManager/stdafx.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : include file for standard system include files,
# or project specific include files that are used frequently,
# but are changed infrequently

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef STRICT  (preprocessor? i barely know her)
STRICT = True
# #endif

# Modify the following defines if you have to target a platform prior to the ones specified below.
# Refer to MSDN for the latest info on corresponding values for different platforms.
# #ifndef WINVER				// Allow use of features specific to Windows XP or later.
WINVER = 0x0501 // Change self to the appropriate value to target other versions of Windows.
# #endif

# #ifndef _WIN32_WINNT		// Allow use of features specific to Windows XP or later.
_WIN32_WINNT = 0x0501 // Change self to the appropriate value to target other versions of Windows.
# #endif

# #ifndef _WIN32_WINDOWS		// Allow use of features specific to Windows 98 or later.
_WIN32_WINDOWS = 0x0410 // Change self to the appropriate value to target Windows Me or later.
# #endif

# #ifndef _WIN32_IE			// Allow use of features specific to IE 6.0 or later.
_WIN32_IE = 0x0600 // Change self to the appropriate value to target other versions of IE.
# #endif

_ATL_APARTMENT_THREADED = True
_ATL_NO_AUTOMATIC_NAMESPACE = True

_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

import stdio  # surely this is on PyPI
import atlbase  # surely this is on PyPI
import atlcom  # surely this is on PyPI
import atlwin  # surely this is on PyPI
import atltypes  # surely this is on PyPI
import atlctl  # surely this is on PyPI
import atlhost  # surely this is on PyPI

from NCSgtObject import *  # noqa: F403 (it is fine)

from ATL import *
