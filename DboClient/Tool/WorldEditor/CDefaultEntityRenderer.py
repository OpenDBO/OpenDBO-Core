# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CDefaultEntityRenderer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CDefaultEntityRenderer.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CDefaultEntityRenderer.cpp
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

from CDefaultEntityRenderer import *  # noqa: F403 (it is fine)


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
    return True


#-----------------------------------------------------------------------------
# Name			: EndRenderState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EndRenderState(self) -> "RwBool":
    return True


#*****************************************************************************
#
# End of File : CDefaultEntityRenderer.cpp
#
#*****************************************************************************
