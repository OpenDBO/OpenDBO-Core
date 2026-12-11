# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlBugTrap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlBugTrap.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from BugTrap import *  # noqa: F403 (it is fine)

# #ifdef _UNICODE  (preprocessor? i barely know her)
# #pragma comment(lib, "BugTrapU.lib")  // Link to Unicode DLL
# #else
# #pragma comment(lib, "BugTrap.lib")      // Link to ANSI DLL
# #endif

#
# \ingroup NtlCore
# \brief BugTrap을 이용하는 클래스 (http://www.codeproject.com/tools/BugTrap.asp)
# 이 헤더만 Include하면 프로그램이 뻑날때 버그트랩이 실행된다.
# 출력 메시지를 변경하기 위해서는 cpp 파일의 주석을 참조한다.
# \date 2006-12-08
# \author agebreak
class CNtlBugTrap:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

g_dumpTrap: "CNtlBugTrap" = None
