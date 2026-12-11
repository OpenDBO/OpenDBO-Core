# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/stdafx.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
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


WIN32_LEAN_AND_MEAN = // Exclude rarely-used stuff from Windows headers


# Turn-off this Warning for BoundsChecker

# #pragma warning( disable:4651 )
# #pragma warning( disable:4652 )
# #pragma warning( disable:4653 )
# #pragma warning( disable:4748 )
# #pragma warning( disable:4100 )
# #pragma warning( disable:4996 )


##include <ws2tcpip.h>
import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI
import tchar  # surely this is on PyPI
import stdio  # surely this is on PyPI

# #if defined(_WIN32)  (preprocessor? i barely know her)
import wincrypt  # surely this is on PyPI
# #endif

# TODO: reference additional headers your program requires here
