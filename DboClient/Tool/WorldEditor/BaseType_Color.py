# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType_Color.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType_Color.cpp` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType_Color.cpp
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

from BaseType_Color import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

const SColorFloat SColorFloat.COLOR_BLANK = SColorFloat( 0.0, 0.0, 0.0, 0.0 )
const SColorFloat SColorFloat.COLOR_BLACK = SColorFloat( 0.0, 0.0, 0.0, 1.0 )
const SColorFloat SColorFloat.COLOR_RED = SColorFloat( 1.0, 0.0, 0.0, 1.0 )
const SColorFloat SColorFloat.COLOR_GREEN = SColorFloat( 0.0, 1.0, 0.0, 1.0 )
const SColorFloat SColorFloat.COLOR_BLUE = SColorFloat( 0.0, 0.0, 1.0, 1.0 )
const SColorFloat SColorFloat.COLOR_WHITE = SColorFloat( 1.0, 1.0, 1.0, 1.0 )

const SColorInt SColorInt.COLOR_BLANK = SColorInt( 0, 0, 0, 0 )
const SColorInt SColorInt.COLOR_BLACK = SColorInt( 0, 0, 0, 255 )
const SColorInt SColorInt.COLOR_RED = SColorInt( 255, 0, 0, 255 )
const SColorInt SColorInt.COLOR_GREEN = SColorInt( 0, 255, 0, 255 )
const SColorInt SColorInt.COLOR_BLUE = SColorInt( 0, 0, 255, 255 )
const SColorInt SColorInt.COLOR_WHITE = SColorInt( 255, 255, 255, 255 )


#-----------------------------------------------------------------------------
# Name			: ConvertFromFloat
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertFromFloat(self, pColorFloat) -> None:
    Assert( pColorFloat != None )

    RwRGBAFromRwRGBAReal( self, pColorFloat )


#-----------------------------------------------------------------------------
# Name			: ConvertToFloat
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToFloat(self, pColorFloat) -> None:
    Assert( pColorFloat != None )

    RwRGBARealFromRwRGBA( pColorFloat.GetRwRGBAReal(), GetRwRGBA() )


#-----------------------------------------------------------------------------
# Name			: ConvertFromInt
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertFromInt(self, pColorInt) -> None:
    Assert( pColorInt != None )

    RwRGBARealFromRwRGBA( self, pColorInt.GetRwRGBA() )


#-----------------------------------------------------------------------------
# Name			: ConvertToInt
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToInt(self, pColorInt) -> None:
    Assert( pColorInt != None )

    RwRGBAFromRwRGBAReal( pColorInt, self )


#*****************************************************************************
#
# End of File : BaseType_Color.cpp
#
#*****************************************************************************
