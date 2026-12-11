# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/AssemblyGeometry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/AssemblyGeometry.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ASSEMBLY_GEOMETRY_INCLUDED  (preprocessor? i barely know her)
ASSEMBLY_GEOMETRY_INCLUDED = True

from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from platform_support.LargeIntegers import *  # noqa: F403 (it is fine)

class nAssemblyGeometry:  # namespace (namespaces are just classes if you squint)

    eSide: "inline" = None
    side(tSigned32 baseX, tSigned32 baseY, tSigned32 testX, tSigned32 testY)
        #    assertC(SIDE_CENTRE == 0);
        #    assertC(SIDE_LEFT == 1);
        #    assertC(SIDE_RIGHT == 2);
        tSigned32 lhs, rhs
        _asm
            mov eax, baseY
            testX: "imul" = None
            asmlabel_multipliedoutof32bits: "jc" = None
            mov lhs, eax
            mov eax, baseX
            testY: "imul" = None
            asmlabel_multipliedoutof32bits: "jc" = None
            mov rhs, eax
        if lhs < rhs:
            return SIDE_LEFT
        if lhs == rhs:
            return SIDE_CENTRE
        return SIDE_RIGHT
        asmlabel_multipliedoutof32bits:
            pass  # TODO(snake): port the rest of this
        cLargeInteger2 lhs64, rhs64
        nLargeIntegers.multiply(testX, baseY, lhs64)
        nLargeIntegers.multiply(testY, baseX, rhs64)
        if lhs64 < rhs64:
            return SIDE_LEFT
        if lhs64 == rhs64:
            return SIDE_CENTRE
        return SIDE_RIGHT


# #endif
