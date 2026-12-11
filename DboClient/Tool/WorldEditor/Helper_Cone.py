# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/Helper_Cone.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/Helper_Cone.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : Helper_Cone.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)

from Helper import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name			: CreateCone
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateCone(pRenderInfo, pSize, iDirection) -> "RwBool":
    # Local Apex

    match iDirection:
        case 0:
            RwIm3DVertexSetPos( pRenderInfo.pVertices[0], pSize.y, 0.0, 0.0 )
            RwIm3DVertexSetRGBA( pRenderInfo.pVertices[0], 255, 0, 0, 255 )

            fBaseRadius: "RwReal" = None
            fBaseXPos: "RwReal" = None
            fBaseZPos: "RwReal" = None

            for iBaseIndex in range(1, pRenderInfo.iVertexCount):
                fBaseRadius = 2.0 * rwPI * RwReal(iBaseIndex) / RwReal(pRenderInfo.iVertexCount - 2)
                fBaseXPos = cosf( fBaseRadius ) * pSize.x
                fBaseZPos = sinf( fBaseRadius ) * pSize.x

                RwIm3DVertexSetPos( pRenderInfo.pVertices[iBaseIndex], 0.0, fBaseXPos, fBaseZPos )
                RwIm3DVertexSetRGBA( pRenderInfo.pVertices[iBaseIndex], 128, 0, 0, 128 )

            break

        case 1:
            RwIm3DVertexSetPos( pRenderInfo.pVertices[0], 0.0, pSize.y, 0.0 )
            RwIm3DVertexSetRGBA( pRenderInfo.pVertices[0], 0, 255, 0, 255 )

            fBaseRadius: "RwReal" = None
            fBaseXPos: "RwReal" = None
            fBaseZPos: "RwReal" = None

            for iBaseIndex in range(1, pRenderInfo.iVertexCount):
                fBaseRadius = 2.0 * rwPI * RwReal(iBaseIndex) / RwReal(pRenderInfo.iVertexCount - 2)
                fBaseXPos = cosf( fBaseRadius ) * pSize.x
                fBaseZPos = -sinf( fBaseRadius ) * pSize.x

                RwIm3DVertexSetPos( pRenderInfo.pVertices[iBaseIndex], fBaseXPos, 0.0, fBaseZPos )
                RwIm3DVertexSetRGBA( pRenderInfo.pVertices[iBaseIndex], 0, 128, 0, 128 )

            break

        case 2:
            RwIm3DVertexSetPos( pRenderInfo.pVertices[0], 0.0, 0.0, pSize.y )
            RwIm3DVertexSetRGBA( pRenderInfo.pVertices[0], 0, 0, 255, 255 )

            fBaseRadius: "RwReal" = None
            fBaseXPos: "RwReal" = None
            fBaseZPos: "RwReal" = None

            for iBaseIndex in range(1, pRenderInfo.iVertexCount):
                fBaseRadius = 2.0 * rwPI * RwReal(iBaseIndex) / RwReal(pRenderInfo.iVertexCount - 2)
                fBaseXPos = cosf( fBaseRadius ) * pSize.x
                fBaseZPos = sinf( fBaseRadius ) * pSize.x

                RwIm3DVertexSetPos( pRenderInfo.pVertices[iBaseIndex], fBaseXPos, fBaseZPos, 0.0 )
                RwIm3DVertexSetRGBA( pRenderInfo.pVertices[iBaseIndex], 0, 0, 128, 128 )

            break

    return True


#-----------------------------------------------------------------------------
# Name			: RenderCone
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderCone(pRenderInfo, pMatrix) -> "RwBool":
    #	RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)TRUE);
    #	RwRenderStateSet(rwRENDERSTATESRCBLEND, (void *)rwBLENDSRCALPHA);
    #	RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void *)rwBLENDINVSRCALPHA);

    if RwIm3DTransform( pRenderInfo.pVertices, pRenderInfo.iVertexCount, pMatrix, 0 ):
        RwIm3DRenderPrimitive( rwPRIMTYPETRIFAN )

        RwIm3DEnd()

    #	RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)FALSE);

    return True


#*****************************************************************************
#
# End of File : Helper_Cone.cpp
#
#*****************************************************************************
