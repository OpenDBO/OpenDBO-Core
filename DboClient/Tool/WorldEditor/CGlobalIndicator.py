# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CGlobalIndicator.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CGlobalIndicator.cpp` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CGlobalIndicator.cpp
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

from CGlobalIndicator import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CGlobalIndicator * CGlobalIndicator.m_pInstance = None


#-----------------------------------------------------------------------------
# Name			: CreateInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInstance(self) -> "RwBool":
    if m_pInstance == None:
        m_pInstance = NTL_NEW CGlobalIndicator

        if m_pInstance != None:
            return True

    return False


#-----------------------------------------------------------------------------
# Name			: DestroyInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyInstance(self) -> None:
    if m_pInstance != None:
        NTL_DELETE( m_pInstance )
        m_pInstance = None

    return


#-----------------------------------------------------------------------------
# Name			: CGlobalIndicator
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __init__(self):
    Init()

    return


#-----------------------------------------------------------------------------
# Name			: ~CGlobalIndicator
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __del__(self):
    Destroy()

    return


#-----------------------------------------------------------------------------
# Name			: Init
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Init(self) -> None:
    cSerializer: "CSerializer" = None

    cSerializer.LoadFromFile( RWSTRING( "Enviroment.ini" ) )

    #	SetCameraMoveSpeedByKeyboard( cSerializer.SearchStringAndGetFloat( "#CameraMoveSpeedByKeyboard" ) );
    #	SetCameraRotateSpeedByKeyboard( cSerializer.SearchStringAndGetFloat( "#CameraRotateSpeedByKeyboard" ) );
    #	SetCameraMoveSpeedByMouse( cSerializer.SearchStringAndGetFloat( "#CameraMoveSpeedByMouse" ) );
    #	SetCameraRotateSpeedByMouse( cSerializer.SearchStringAndGetFloat( "#CameraRotateSpeedByMouse" ) );

    SetCameraMoveSpeedByKeyboard( 100.0 )
    SetCameraRotateSpeedByKeyboard( 100.0 )
    SetCameraMoveSpeedByMouse( 100.0 )
    SetCameraRotateSpeedByMouse( 100.0 )

    for iTextIndex in range(0, 16):
        ZeroMemory( m_TextBuffer[iTextIndex], len( RwChar ) * 256 )

    return


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CGlobalIndicator::Destroy" )

    END_FUNCTION_VOID()


#*****************************************************************************
#
# End of File : CGlobalIndicator.cpp
#
#*****************************************************************************
