# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSkyEntityRenderer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CSkyEntityRenderer.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSkyEntityRenderer.cpp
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

from CSkyEntityRenderer import *  # noqa: F403 (it is fine)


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
    RwD3D9SetRenderState( D3DRS_ZENABLE, False )
    RwRenderStateSet( rwRENDERSTATEFOGENABLE, False )

    return True


#-----------------------------------------------------------------------------
# Name			: EndRenderState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EndRenderState(self) -> "RwBool":
    RwRenderStateSet( rwRENDERSTATEFOGENABLE, True )
    RwD3D9SetRenderState( D3DRS_ZENABLE, True )

    return True


#*****************************************************************************
#
# End of File : CSkyEntityRenderer.cpp
#
#*****************************************************************************
