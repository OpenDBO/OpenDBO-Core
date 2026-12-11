# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSkyEntityRenderer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CSkyEntityRenderer.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSkyEntityRenderer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_SKY_ENTITY_RENDERER_H__  (preprocessor? i barely know her)
__C_SKY_ENTITY_RENDERER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntityRenderer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CSkyEntityRenderer
# Desc       :
# Author     :
#=============================================================================

class CSkyEntityRenderer(CEntityRenderer):
    # public:  (we are all consenting adults here)

    def __init__(self):
        Create()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rRenderer): ...

    self.operator = ( const CSkyEntityRenderer & rRenderer )

    # public:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)

    def BeginRenderState(self) -> "RwBool": ...
    def EndRenderState(self) -> "RwBool": ...


#=============================================================================
# End of Class : CSkyEntityRenderer
#=============================================================================

# #endif //__C_SKY_ENTITY_RENDERER_H__

#*****************************************************************************
#
# End of File : CSkyEntityRenderer.h
#
#*****************************************************************************
