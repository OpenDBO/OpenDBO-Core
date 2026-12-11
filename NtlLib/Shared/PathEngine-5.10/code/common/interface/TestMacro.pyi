# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/interface/TestMacro.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/interface/TestMacro.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from common.interface.Assert import *  # noqa: F403 (it is fine)
test = lambda expr: assertR(expr)
TEST_MAIN = lambda name: void name()
