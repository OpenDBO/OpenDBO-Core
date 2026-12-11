# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoader.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPathSeamlessLoader.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 19
# Abstract		: Pathengine seamless loader
#
# Desc:
#

# #ifndef _NTL_PATH_SEAMLESS_LOADER_H_  (preprocessor? i barely know her)
_NTL_PATH_SEAMLESS_LOADER_H_ = True


CNtlPathSeamlessLoadingManager = object  # forward declaration (python: "what is a forward declaration")

class CNtlPathSeamlessLoader:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...

    def ThreadFunc(self, pParam) -> "int __stdcall": ...

    def Destroy(self) -> None: ...
    # protected:  (we are all consenting adults here)
    self.m_pManager: "CNtlPathSeamlessLoadingManager" = None


# #endif
