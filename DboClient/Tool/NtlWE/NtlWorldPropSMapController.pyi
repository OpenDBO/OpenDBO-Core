# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropSMapController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropSMapController.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldpropbasetemplate import *  # noqa: F403 (it is fine)


class CNtlWorldPropSMapController(CNtlWorldPropBaseTemplate):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def LoadPropImage(self, pTexName, IdxProp) -> "VOID": ...
    def AppendPropDat(self, PosTile, _PropDat) -> "VOID": ...
    def DeletePropDat(self, PosTile, _PropDat) -> "VOID": ...
    def SavePropImage(self, Width, Height, Depth, IdxProp, pIdxName) -> "VOID": ...

# 하위 4바이트로 표현할수 있는 모든 수치값들을 스크립트 인덱스로 표현하자고 얘기했다. 이때 테이블은 따로 작성
