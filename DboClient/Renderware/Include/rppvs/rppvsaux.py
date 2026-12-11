# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppvs/rppvsaux.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppvs/rppvsaux.c` (210 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Potentially Visible Set plug-in

#
#
# file :     rppvsaux.c
#
# abstract : handle culling of worldsectors in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
from rppvsaux import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)


_rpPVSPolyListPtr
_rpPVScreateNode(_rpPVSPolyRecord * t)
    addition: "_rpPVSPolyListPtr" = None

    RWFUNCTION(RWSTRING("_rpPVScreateNode"))

    addition = RwMalloc(len(_rpPVSPolyList), rwID_GPVSPLUGIN | rwMEMHINTDUR_EVENT)
    addition.data = *t
    addition.next = None

    RWRETURN(addition)

void
_rpPVSaddendII(_rpPVSPolyListPtr * end, _rpPVSPolyRecord * t)
    addition: "_rpPVSPolyListPtr" = None

    RWFUNCTION(RWSTRING("_rpPVSaddendII"))

    addition = RwMalloc(len(_rpPVSPolyList), rwID_GPVSPLUGIN | rwMEMHINTDUR_EVENT)

    addition.data = *t
    addition.next = None

    if *end != None:
        (*end).next = addition
        (*end) = (*end).next
    else:
        (*end) = addition

    RWRETURNVOID()

void
_rpPVSaddendIIp(_rpPVSPolyPtr * end, RwV3d * t)
    addition: "_rpPVSPolyPtr" = None

    RWFUNCTION(RWSTRING("_rpPVSaddendIIp"))

    addition = RwMalloc(len(_rpPVSPoly), rwID_GPVSPLUGIN | rwMEMHINTDUR_EVENT)

    addition.v.x = t.x
    addition.v.y = t.y
    addition.v.z = t.z

    addition.next = None

    if *end != None:
        (*end).next = addition
        (*end) = (*end).next
    else:
        (*end) = addition

    RWRETURNVOID()

void
_rpPVSDestroyPolyList(_rpPVSPolyListPtr * P)
    temp: "_rpPVSPolyListPtr" = None

    RWFUNCTION(RWSTRING("_rpPVSDestroyPolyList"))

    while (*P) != None:
        temp = (*P)
        (*P) = (*P).next
        RwFree(temp)
        temp = None

    RWRETURNVOID()

void
_rpPVSDestroyPoly(_rpPVSPolyPtr * P)
    temp: "_rpPVSPolyPtr" = None

    RWFUNCTION(RWSTRING("_rpPVSDestroyPoly"))

    while (*P) != None:
        temp = (*P)
        (*P) = (*P).next
        RwFree(temp)
        temp = None

    RWRETURNVOID()

RwInt32
_rpPVSLinkCardinality(_rpPVSPolyListPtr list)
    i = 0
    temp = list

    RWFUNCTION(RWSTRING("_rpPVSLinkCardinality"))
    while temp != None:
        i += 1
        temp = temp.next
    RWRETURN(i)

RwInt32
_rpPVSLinkCardinality2(_rpPVSPolyPtr list)
    i = 0
    temp = list

    RWFUNCTION(RWSTRING("_rpPVSLinkCardinality2"))

    while temp != None:
        i += 1
        temp = temp.next
    RWRETURN(i)

static RpWorldSector *
def PVSGetNumSectors(worldSector, pData):
    RWFUNCTION(RWSTRING("PVSGetNumSectors"))
    RWASSERT(worldSector)
    RWASSERT(pData)

    if worldSector and pData:
        # Increase the counter
        (*pData)++

        RWRETURN(worldSector)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

RwInt32
_rpPVSWorldGetNumWorldSectors(RpWorld * world)
    RWFUNCTION(RWSTRING("_rpPVSWorldGetNumWorldSectors"))
    RWASSERT(world)

    if world:
        nCount = 0

        RpWorldForAllWorldSectors(world, PVSGetNumSectors, nCount)

        RWRETURN(nCount)

    RWERROR((E_RW_NULLP))
    RWRETURN(-1)
