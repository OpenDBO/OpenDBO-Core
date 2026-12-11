# -*- coding: utf-8 -*-
"""
NtlLib/Client/NtlClientNet/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Client/NtlClientNet/stdafx.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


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

import iostream  # surely this is on PyPI
import tchar  # surely this is on PyPI

# Additional headers required for the program are referenced here.
from NtlBase import *  # noqa: F403 (it is fine)
