# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lua_2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lua.hpp` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# lua.hpp
# Lua header files for C++
# <<extern "C">> not supplied automatically because Lua also compiles as C++

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    from lua import *  # noqa: F403 (it is fine)
    from lualib import *  # noqa: F403 (it is fine)
    from lauxlib import *  # noqa: F403 (it is fine)
