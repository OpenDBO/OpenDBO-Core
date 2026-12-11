# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/luac.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/luac.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#/ Lua 컴파일을 위해 자체 추가한 헤더파일 (by agebreak)

def ComplieLua(argc, argv) -> "int": ...
