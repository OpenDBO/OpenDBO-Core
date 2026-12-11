# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlanetHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlanetHandler.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)


sNTL_FIELD_PROP = object  # forward declaration (python: "what is a forward declaration")


class CNtlPLPlanetHandler(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pPlanetGroupReal = [None] * dNTLPL_PLANET_MAX_CNT  # was CNtlPLPlanet[dNTLPL_PLANET_MAX_CNT]
    self.m_pPlanetGroupDumm = [None] * dNTLPL_PLANET_MAX_CNT  # was CNtlPLPlanet[dNTLPL_PLANET_MAX_CNT]

    # protected:  (we are all consenting adults here)
    def IsInterpolationNeeded(self, _pNewFieldProp) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> None: ...
    def SetVisible(self, bVisible) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_bVisible: "RwBool" = None
