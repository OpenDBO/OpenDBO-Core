# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CTreeEntityRenderer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CTreeEntityRenderer.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CTreeEntityRenderer.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CTreeEntityRenderer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: BeginRenderState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def BeginRenderState(self) -> "RwBool":
    RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLNONE )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0xA0 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

    return True


#-----------------------------------------------------------------------------
# Name			: EndRenderState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EndRenderState(self) -> "RwBool":
    RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLBACK )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0x00 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONNAALPHATESTFUNCTION )

    return True


#*****************************************************************************
#
# End of File : CTreeEntityRenderer.cpp
#
#*****************************************************************************
