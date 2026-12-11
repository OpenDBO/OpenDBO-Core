# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/NaviToolUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/NaviToolUtil.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NAVI_TOOL_UTIL_H_  (preprocessor? i barely know her)
_NAVI_TOOL_UTIL_H_ = True

import vector  # surely this is on PyPI
import string  # surely this is on PyPI

def StringTokenize(vecstrOutToken, strText, strDelimiters) -> None: ...

# #endif
