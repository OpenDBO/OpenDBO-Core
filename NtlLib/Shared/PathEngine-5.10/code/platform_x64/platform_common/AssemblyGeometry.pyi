# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/AssemblyGeometry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/AssemblyGeometry.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# Thomas Young, PathEngine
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
        #    tSigned32 lhs, rhs;
        #    _asm
        #    {
        #        mov eax, baseY
        #        imul testX
        #        jc asmlabel_multipliedoutof32bits
        #        mov lhs, eax
        #        mov eax, baseX
        #        imul testY
        #        jc asmlabel_multipliedoutof32bits
        #        mov rhs, eax
        #    }
        #    if(lhs < rhs)
        #    {
        #        return SIDE_LEFT;
        #    }
        #    if(lhs == rhs)
        #    {
        #        return SIDE_CENTRE;
        #    }
        #    return SIDE_RIGHT;
        #asmlabel_multipliedoutof32bits:
        tSigned64 lhs, rhs
        lhs = testX
        lhs *= baseY
        rhs = testY
        rhs *= baseX
        if lhs < rhs:
            return SIDE_LEFT
        if lhs == rhs:
            return SIDE_CENTRE
        return SIDE_RIGHT


# #endif
