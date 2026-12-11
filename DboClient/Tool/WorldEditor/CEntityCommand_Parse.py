# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCommand_Parse.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCommand_Parse.cpp` (258 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCommand_Parse.cpp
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

from CSerializer import *  # noqa: F403 (it is fine)

from CAtomicEntityProperty import *  # noqa: F403 (it is fine)
from CClumpEntityProperty import *  # noqa: F403 (it is fine)
from CLightEntityProperty import *  # noqa: F403 (it is fine)
from CCameraEntityProperty import *  # noqa: F403 (it is fine)
from CWorldEntityProperty import *  # noqa: F403 (it is fine)
from CFogEntityProperty import *  # noqa: F403 (it is fine)
from CSkyEntityProperty import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CEntityCommand import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: ParseDestroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseDestroy(self, pSerializer, riPosition) -> "RwBool":
    m_eType = ENTITY_COMMAND_TYPE_DESTROY

    pExtProperty = NTL_NEW( SEntityDestroyProperty )
    Assert( pExtProperty != None )
    m_pExtData = pExtProperty

    pWord = pSerializer.GetWord( riPosition )
    Assert( pWord != None )

    if pWord.IsInteger() == False:
        return False

    pExtProperty.SetUniqueID( RwUInt32(pWord.GetInteger()) )

    return True


#-----------------------------------------------------------------------------
# Name			: ParseMove
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseMove(self, pSerializer, riPosition) -> "RwBool":
    m_eType = ENTITY_COMMAND_TYPE_MOVE

    pExtProperty = NTL_NEW( SEntityMoveProperty )
    Assert( pExtProperty != None )
    m_pExtData = pExtProperty

    # Unique ID

    pWord = pSerializer.GetWord( riPosition )
    Assert( pWord != None )

    if pWord.IsInteger() == False:
        return False

    pExtProperty.SetUniqueID( RwUInt32(pWord.GetInteger()) )

    # Origin

    pWord = pSerializer.GetWord( riPosition += 1 )
    Assert( pWord != None )

    if pWord.IsString() != False:
        if _tcscmp( pWord.GetString(), "#add" ) == 0:
            pExtProperty.SetAdded( True )
        elif _tcscmp( pWord.GetString(), "#set" ) == 0:
            pExtProperty.SetAdded( False )

        riPosition += 1

    # Location

    pExtProperty.Location.x = pSerializer.GetFloat( riPosition )
    pExtProperty.Location.y = pSerializer.GetFloat( riPosition += 1 )
    pExtProperty.Location.z = pSerializer.GetFloat( riPosition += 1 )

    return True


#-----------------------------------------------------------------------------
# Name			: ParseRotate
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseRotate(self, pSerializer, riPosition) -> "RwBool":
    m_eType = ENTITY_COMMAND_TYPE_ROTATE

    pExtProperty = NTL_NEW( SEntityRotateProperty )
    Assert( pExtProperty != None )
    m_pExtData = pExtProperty

    # Unique ID

    pWord = pSerializer.GetWord( riPosition )
    Assert( pWord != None )

    if pWord.IsInteger() == False:
        return False

    pExtProperty.SetUniqueID( RwUInt32(pWord.GetInteger()) )

    # Origin

    pWord = pSerializer.GetWord( riPosition += 1 )
    Assert( pWord != None )

    if pWord.IsString() != False:
        if _tcscmp( pWord.GetString(), "#add" ) == 0:
            pExtProperty.SetAdded( True )
        elif _tcscmp( pWord.GetString(), "#set" ) == 0:
            pExtProperty.SetAdded( False )

        riPosition += 1

    # Rotation

    pExtProperty.Rotation.SetYaw( pSerializer.GetFloat( riPosition ) )
    pExtProperty.Rotation.SetPitch( pSerializer.GetFloat( riPosition += 1 ) )
    pExtProperty.Rotation.SetRoll( pSerializer.GetFloat( riPosition += 1 ) )

    return True


#-----------------------------------------------------------------------------
# Name			: ParseScale
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseScale(self, pSerializer, riPosition) -> "RwBool":
    m_eType = ENTITY_COMMAND_TYPE_SCALE

    pExtProperty = NTL_NEW( SEntityScaleProperty )
    Assert( pExtProperty != None )
    m_pExtData = pExtProperty

    # Unique ID

    pWord = pSerializer.GetWord( riPosition )
    Assert( pWord != None )

    if pWord.IsInteger() == False:
        return False

    pExtProperty.SetUniqueID( RwUInt32(pWord.GetInteger()) )

    # Origin

    pWord = pSerializer.GetWord( riPosition += 1 )
    Assert( pWord != None )

    if pWord.IsString() != False:
        if _tcscmp( pWord.GetString(), "#add" ) == 0:
            pExtProperty.SetAdded( True )
        elif _tcscmp( pWord.GetString(), "#set" ) == 0:
            pExtProperty.SetAdded( False )

        riPosition += 1

    # Scale

    pExtProperty.Scale.SetX( pSerializer.GetFloat( riPosition ) )
    pExtProperty.Scale.SetY( pSerializer.GetFloat( riPosition += 1 ) )
    pExtProperty.Scale.SetZ( pSerializer.GetFloat( riPosition += 1 ) )

    return True


#-----------------------------------------------------------------------------
# Name			: ParseScale
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseSector(self, pSerializer, riPosition) -> "RwBool":
    m_eType = ENTITY_COMMAND_TYPE_ETCS

    return True


#*****************************************************************************
#
# End of File : CEntityCommand_Parse.cpp
#
#*****************************************************************************
