# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCollision.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCollision.cpp` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCollision.cpp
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

from CEntity import *  # noqa: F403 (it is fine)

from CEntityCollision import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    SetEntity( None )
    SetDistance( 0.0 )
    SetLocation( SLocation3D.LOCATION_DEFAULT )

    return


#-----------------------------------------------------------------------------
# Name			: Set
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Set(self, pSourceEntityCollision) -> None:
    SetEntity( pSourceEntityCollision.GetEntity() )
    SetDistance( pSourceEntityCollision.GetDistance() )
    SetLocation( pSourceEntityCollision.GetLocation() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityCollision":
    pClone = NTL_NEW CEntityCollision

    pClone.Set( self )

    return pClone


#-----------------------------------------------------------------------------
# Name			: GetLocalOffset
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetLocalOffset(self, pLocalOffset) -> None:
    Assert( pLocalOffset != None )
    Assert( m_pEntity != None )

    RwV3dSubMacro( pLocalOffset, m_pEntity.GetPosition().GetLocation(), m_sLocation )

    return


#*****************************************************************************
#
# End of File : CEntityCollision.cpp
#
#*****************************************************************************
