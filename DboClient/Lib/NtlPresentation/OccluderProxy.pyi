# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/OccluderProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/OccluderProxy.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CNtlPLOccluder_Base = object  # forward declaration (python: "what is a forward declaration")
CNtlOccluderManager = object  # forward declaration (python: "what is a forward declaration")

#
# OccluderProxy 는 Mananger와 Object 간의 연결 고리 역활만 해 준다.

class COccluderProxy:
    # friend CNtlOccluderManager  (python has no friends)

    # public:  (we are all consenting adults here)
    class EOccluderProxyState(IntEnum):
        EOCCLUDER_CHECK = 0  # INIT
        EOCCLUDER_NONE = 1
        EOCCLUDER_CULLED = 2

    class EOccluderQueryType(IntEnum):
        EOCCLUDER_SPHERE = 0
        EOCCLUDER_BOX = 1

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    def CreateOccluderProxy(self, fOccluderQueryUpdateTime, uiTestNum) -> "RwBool": ...
    def DestroyOccluderProxy(self) -> None: ...

    def OccluderQuery(self, eType, eFlag, pData, uiTestCnt) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SOCCLDER_PROXY_DATA:
        self.pPLOccluder: "CNtlPLOccluder_Base" = None
        self.eOccluderProxyState: "EOccluderProxyState" = None
        self.fOccluderQueryUpdateTime: "RwReal" = None

    self.m_uiOccluderTestNum: "RwUInt32" = None
    self.m_fOccluderQueryTime: "RwReal" = None
    self.m_pOccluderProxyData: "SOCCLDER_PROXY_DATA" = None
