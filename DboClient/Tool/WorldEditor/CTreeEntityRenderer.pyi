# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CTreeEntityRenderer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CTreeEntityRenderer.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CTreeEntityRenderer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_TREE_ENTITY_RENDERER_H__  (preprocessor? i barely know her)
__C_TREE_ENTITY_RENDERER_H__ = True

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
# Name       : CTreeEntityRenderer
# Desc       :
# Author     :
#=============================================================================

class CTreeEntityRenderer(CEntityRenderer):
    # public:  (we are all consenting adults here)

    def __init__(self):
        Create()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rRenderer): ...

    self.operator = ( const CTreeEntityRenderer & rRenderer )

    # public:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)

    def BeginRenderState(self) -> "RwBool": ...
    def EndRenderState(self) -> "RwBool": ...


#=============================================================================
# End of Class : CTreeEntityRenderer
#=============================================================================

# #endif //__C_TREE_ENTITY_RENDERER_H__

#*****************************************************************************
#
# End of File : CTreeEntityRenderer.h
#
#*****************************************************************************
