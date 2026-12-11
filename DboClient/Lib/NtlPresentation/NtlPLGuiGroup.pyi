# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGuiGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGuiGroup.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPLGuiGroup.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2007. 12. 13
# Abstract		: PL단의 Gui group을 생성한다
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

CNtlPLSceneChangerGui = object  # forward declaration (python: "what is a forward declaration")
CNtlPLProfilerGui = object  # forward declaration (python: "what is a forward declaration")


class CNtlPLGuiGroup:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pSceneChanger: "CNtlPLSceneChangerGui" = None
    self.m_pProfilerGui: "CNtlPLProfilerGui" = None
