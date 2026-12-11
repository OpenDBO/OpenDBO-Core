# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrush3DCircle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrush3DCircle.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from rwplcore import *  # noqa: F403 (it is fine)


dPOINT_NUM4CIRCLE = (20)


class CNtlWorldBrush3DCircle:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Render(self, _pSphere) -> "VOID": ...
