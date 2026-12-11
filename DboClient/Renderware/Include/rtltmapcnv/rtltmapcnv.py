# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/rtltmapcnv.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/rtltmapcnv.c` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI

from rtltmapcnv import *  # noqa: F403 (it is fine)

#
# Local Defines

#
# Public Globals

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
RtLtMapConverStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

rtLtMapCnvUVtxUserDataName = RWSTRING("rtLtMapCnvVTXDATA_U")
rtLtMapCnvVVtxUserDataName = RWSTRING("rtLtMapCnvVTXDATA_V")
rtLtMapCnvPolyUserDataName = RWSTRING("rtLtMapCnvPOLYDATA")

#
# Local (Static) Prototypes

#
# Local Structures

#
# Image Cache

#
# Image linked list system :
# - the list parameters can be null at all time
# - there is a double check : assert + error recovery, as should have all
# the fonctions of the toolkit.

rtLtMapCnvImageList *
_rtLtMapCnvImageCacheGet( const rtLtMapCnvImageList *list, const RwChar *name)
    item: "rtLtMapCnvImageList" = None
    RWFUNCTION(RWSTRING("_rtLtMapCnvImageCacheGet"))
    RWASSERT(None != name)

    if None != list and None != name:
        item = list

        while None != item:
            if 0 == strcmp(item.name,name):
                RWRETURN(item)

            item = item.next


    RWRETURN(None)

rtLtMapCnvImageList *
_rtLtMapCnvImageCacheAdd( const rtLtMapCnvImageList *list, const RwChar *name)
    item = None
    RWFUNCTION(RWSTRING("_rtLtMapCnvImageCacheAdd"))
    RWASSERT(None != name)

    if None != name:
        item = RwMalloc(len(rtLtMapCnvImageList), rwID_LTMAPCNVTOOLKIT | rwMEMHINTDUR_EVENT)
        if None != item:
            item.next = list
            item.texture = None
            item.image = None

            rwstrdup(item.name,name)

    RWRETURN(item)

void
_rtLtMapCnvImageCacheDestroy(rtLtMapCnvImageList *list)
    item = None
    next = None

    RWFUNCTION(RWSTRING("_rtLtMapCnvImageCacheDestroy"))
    RWASSERT(None != list)

    if None != list:
        item = list

        while None != item:
            next = item.next

            if None != item.texture:
                RwTextureDestroy(item.texture)

            if None != item.image:
                RwImageDestroy(item.image)

            if None != item.name:
                RwFree(item.name)

            RwFree(item)

            item = next

    RWRETURNVOID()

# #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )
# #endif /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */
