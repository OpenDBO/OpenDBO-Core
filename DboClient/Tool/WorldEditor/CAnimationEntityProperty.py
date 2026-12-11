# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAnimationEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAnimationEntityProperty.cpp` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAnimationEntityProperty.cpp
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

from CAnimationEntityProperty import *  # noqa: F403 (it is fine)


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
    CEntityProperty.Initialize()

    SetGlobal( False )

    SetAnimationSpeed( 0.0 )
    SetAnimationOffset( 0.0 )

    return


#-----------------------------------------------------------------------------
# Name			: GetProperty
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetProperty(self, pPropertyToGet) -> None:
    CEntityProperty.GetProperty( pPropertyToGet )

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_ANIMATION )

    pAnimationEntityProperty = CAnimationEntityProperty(pPropertyToGet)

    pAnimationEntityProperty.SetAnimationSpeed( GetAnimationSpeed() )
    pAnimationEntityProperty.SetAnimationOffset( GetAnimationOffset() )

    return


#-----------------------------------------------------------------------------
# Name			: SetProperty
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetProperty(self, pPropertyToSet) -> None:
    CEntityProperty.SetProperty( pPropertyToSet )

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_ANIMATION )

    pAnimationEntityProperty = CAnimationEntityProperty(pPropertyToSet)

    SetAnimationSpeed( pAnimationEntityProperty.GetAnimationSpeed() )
    SetAnimationOffset( pAnimationEntityProperty.GetAnimationOffset() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CAnimationEntityProperty
    Assert( pClonedProperty != None )

    GetProperty( pClonedProperty )

    return CEntityProperty(pClonedProperty)


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    CEntityProperty.Destroy()

    return


#-----------------------------------------------------------------------------
# Name			: IsValid
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValid(self) -> "RwBool":
    return True


#*****************************************************************************
#
# End of File : CAnimationEntityProperty.cpp
#
#*****************************************************************************
