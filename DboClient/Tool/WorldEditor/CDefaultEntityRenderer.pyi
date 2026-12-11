# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CDefaultEntityRenderer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CDefaultEntityRenderer.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CDefaultEntityRenderer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_DEFAULT_ENTITY_RENDERER_H__  (preprocessor? i barely know her)
__C_DEFAULT_ENTITY_RENDERER_H__ = True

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
# Name       : CDefaultEntityRenderer
# Desc       :
# Author     :
#=============================================================================

class CDefaultEntityRenderer(CEntityRenderer):
    # public:  (we are all consenting adults here)

    def __init__(self):
        Create()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rRenderer): ...

    self.operator = ( const CDefaultEntityRenderer & rRenderer )

    # public:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)

    def BeginRenderState(self) -> "RwBool": ...
    def EndRenderState(self) -> "RwBool": ...


#=============================================================================
# End of Class : CDefaultEntityRenderer
#=============================================================================

# #endif //__C_DEFAULT_ENTITY_RENDERER_H__

#*****************************************************************************
#
# End of File : CDefaultEntityRenderer.h
#
#*****************************************************************************
