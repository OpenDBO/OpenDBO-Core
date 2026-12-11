# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/GetAllOfType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/GetAllOfType.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef GET_ALL_OF_TYPE_INCLUDED  (preprocessor? i barely know her)
GET_ALL_OF_TYPE_INCLUDED = True

import maya.mfn  # surely this is on PyPI
from common.STL.vector import *  # noqa: F403 (it is fine)

MDagPath = object  # forward declaration (python: "what is a forward declaration")

def GetAllOfType(type, appendTo) -> None: ...
def GetAllSelectedOfType(type, appendTo) -> None: ...

# #endif
