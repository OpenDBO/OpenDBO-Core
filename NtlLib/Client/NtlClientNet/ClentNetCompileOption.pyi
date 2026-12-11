# -*- coding: utf-8 -*-
"""
NtlLib/Client/NtlClientNet/ClentNetCompileOption.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Client/NtlClientNet/ClentNetCompileOption.h` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

__SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__ = 0 // 1 : Send Recv Test Code를 활성화한다 [5/26/2008 SGpro]
