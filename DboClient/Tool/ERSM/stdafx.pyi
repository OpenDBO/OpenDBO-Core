# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSM/stdafx.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : include file for standard system include files,
# or project specific include files that are used frequently, but
# are changed infrequently
#

# pragma once: Python only imports a module once, so this is now a feature

# Modify the following defines if you have to target a platform prior to the ones specified below.
# Refer to MSDN for the latest info on corresponding values for different platforms.
# #ifndef WINVER				// Allow use of features specific to Windows XP or later.  (preprocessor? i barely know her)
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

WIN32_LEAN_AND_MEAN = // Exclude rarely-used stuff from Windows headers
import stdio  # surely this is on PyPI
import tchar  # surely this is on PyPI


_ATL_CSTRING_EXPLICIT_CONSTRUCTORS = // some CString constructors will be explicit

import stdio  # surely this is on PyPI
import atlbase  # surely this is on PyPI
import atlstr  # surely this is on PyPI
import atltime  # surely this is on PyPI

import iostream  # surely this is on PyPI

import string  # surely this is on PyPI
import vector  # surely this is on PyPI

from NCSgtObject import *  # noqa: F403 (it is fine)

from std import *
