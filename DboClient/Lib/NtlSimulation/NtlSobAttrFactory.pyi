# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAttrFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAttrFactory.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobAttFactory.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object attribute factory class
#
# Desc         :
#


# #ifndef __NTL_SOB_ATTR_FACTORY_H__  (preprocessor? i barely know her)
__NTL_SOB_ATTR_FACTORY_H__ = True


CNtlSobAttr = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobAttrFactory:
    # public:  (we are all consenting adults here)

    def CreateSobAttrFactory(self, uiClassId) -> "CNtlSobAttr": ...
    def DeleteSobAttrFactory(self, pSobObj) -> None: ...

# #endif
