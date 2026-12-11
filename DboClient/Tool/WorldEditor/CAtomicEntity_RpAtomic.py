# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntity_RpAtomic.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntity_RpAtomic.cpp` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntity_RpAtomic.cpp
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

from CSceneManager import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

DualPassSrcBlendMode = rwBLENDSRCALPHA
DualPassDestBlendMode = rwBLENDINVSRCALPHA


#-----------------------------------------------------------------------------
# Name			: GetRpGeometry
# Desc			:
# Privilege	:
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpGeometry(self) -> "RpGeometry":
    if GetRpAtomic() == None:
        return None

    return RpAtomicGetGeometry( GetRpAtomic() )


#-----------------------------------------------------------------------------
# Name			: CreateUVAnimation
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateUVAnimation(self) -> "RwBool":
    for iLayer in range(0, GetUVAnimationLayer()):
        m_pUVAnimationMatrix[iLayer] = RwMatrixCreate()

    pRpGeometry = RpAtomicGetGeometry( GetRpAtomic() )
    Assert( pRpGeometry != None )

    #	RwUInt32		iMaterialCount = RpGeometryGetNumMaterials( pRpGeometry );

    pBaseMaterial: "RpMaterial" = None

    pBaseMaterial = RpGeometryGetMaterial( pRpGeometry, 0 )
    Assert( pBaseMaterial != None )

    pDualTexture = RpMatFXMaterialGetDualTexture( pBaseMaterial )
    if pDualTexture == None:
        return True

    pDualTexture = RwTextureRead( RwTextureGetName( pDualTexture ), None )
    if pDualTexture == None:
        return False

    RpMatFXMaterialSetEffects( pBaseMaterial, rpMATFXEFFECTDUALUVTRANSFORM )
    RpMatFXMaterialSetupDualTexture( pBaseMaterial, pDualTexture, DualPassSrcBlendMode, DualPassDestBlendMode )
    RpMatFXMaterialSetUVTransformMatrices( pBaseMaterial, m_pUVAnimationMatrix[E_UV_ANIMATION_LAYER_BASE], m_pUVAnimationMatrix[E_UV_ANIMATION_LAYER_DUAL] )

    RwTextureSetFilterMode( pDualTexture, rwFILTERLINEAR )
    RwTextureSetAddressing( pDualTexture, rwTEXTUREADDRESSWRAP )

    return True


#-----------------------------------------------------------------------------
# Name			: DestroyUVAnimation
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyUVAnimation(self) -> None:
    for iLayer in range(0, GetUVAnimationLayer()):
        if m_pUVAnimationMatrix[iLayer] != None:
            RwMatrixDestroy( m_pUVAnimationMatrix[iLayer] )
            m_pUVAnimationMatrix[iLayer] = None

    return


#-----------------------------------------------------------------------------
# Name			: SetUVAnimationMatrix
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetUVAnimationMatrix(self, eLayer, pPosition, pScale) -> "RwBool":
    if m_pUVAnimationMatrix[eLayer] == None:
        return False

    if pScale == None:
        SetMatrix( m_pUVAnimationMatrix[eLayer], pPosition )

    return True


#*****************************************************************************
#
# End of File : CAtomicEntity_RpAtomic.cpp
#
#*****************************************************************************
