# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntityProperty.cpp` (198 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CCameraEntityProperty.cpp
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

from CCameraEntityProperty import *  # noqa: F403 (it is fine)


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

    SetFov( CAMERA_ENTITY_FOV_DEFAULT )

    SetGlobal( True )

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

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_CAMERA )

    pCameraEntityProperty = CCameraEntityProperty(pPropertyToGet)

    pCameraEntityProperty.SetRasterInfo( GetRasterInfo() )
    pCameraEntityProperty.SetClipPlane( GetClipPlane() )
    pCameraEntityProperty.SetPosition( GetPosition() )
    pCameraEntityProperty.SetBackgroundColor( GetBackgroundColor() )
    pCameraEntityProperty.SetFov( GetFov() )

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

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_CAMERA )

    pCameraEntityProperty = CCameraEntityProperty(pPropertyToSet)

    SetRasterInfo( pCameraEntityProperty.GetRasterInfo() )
    SetClipPlane( pCameraEntityProperty.GetClipPlane() )
    SetPosition( pCameraEntityProperty.GetPosition() )
    SetBackgroundColor( pCameraEntityProperty.GetBackgroundColor() )
    SetFov( pCameraEntityProperty.GetFov() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CCameraEntityProperty
    Assert( pClonedProperty != None )

    GetProperty( pClonedProperty )

    return pClonedProperty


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
# Name			: SetRasterInfo
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRasterInfo(self, pNewRasterInfo) -> None:
    m_sRasterInfo.Set( pNewRasterInfo )

    return


#-----------------------------------------------------------------------------
# Name			: SetRasterInfo
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetClipPlane(self, pNewClipPlane) -> None:
    m_sClipPlane.Assign( pNewClipPlane )

    return


#-----------------------------------------------------------------------------
# Name			: SetPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPosition(self, pNewPosition) -> None:
    m_sPosition.Set( *pNewPosition )

    return


#-----------------------------------------------------------------------------
# Name			: SetBackgroundColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetBackgroundColor(self, pBackgroundColor) -> None:
    m_sBackgroundColor.Set( pBackgroundColor )

    return


#*****************************************************************************
#
# End of File : CCameraEntityProperty.cpp
#
#*****************************************************************************
