# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlPlatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlPlatform.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlPlatform.h
#
# Single entry point for platform-specific code of the server and its libraries.
#
# Windows: includes the same system headers the code always used. Nothing else
#          changes on Windows (the Windows build must stay byte-for-byte the same).
# Linux:   provides the subset of the Win32 / MSVC CRT surface the server uses,
#          implemented on POSIX (NtlPlatformLinux.h / .cpp). The headers in
#          linux_shim/ (windows.h, winsock2.h, tchar.h, ...) forward here, so the
#          existing #include <windows.h> lines keep working without edits.
#
# See docs/LINUX-SERVER.md.
#*****************************************************************************
# #ifndef _NTL_PLATFORM_H_  (preprocessor? i barely know her)
_NTL_PLATFORM_H_ = True

# #if defined(_WIN32)

import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI
import tchar  # surely this is on PyPI
# #ifdef __cplusplus
from NtlWide import *  # noqa: F403 (it is fine)
# #endif

NTL_PLATFORM_WINDOWS = 1

# #else

NTL_PLATFORM_LINUX = 1
from NtlPlatformLinux import *  # noqa: F403 (it is fine)

# #endif

# #endif // _NTL_PLATFORM_H_
