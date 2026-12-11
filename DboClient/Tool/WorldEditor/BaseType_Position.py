# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType_Position.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType_Position.cpp` (368 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType_Position.cpp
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

from BaseType_Position import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

const SLocation3D SLocation3D.LOCATION_DEFAULT = SLocation3D( 0.0, 0.0, 0.0 )
const SLocation3D SLocation3D.SCALE_DEFAULT = SLocation3D( 1.0, 1.0, 1.0 )

const SRotation3D SRotation3D.ROTATION_DEFAULT = SRotation3D( 0.0, 0.0, 0.0 )

const SPosition3D SPosition3D.POSITION_DEFAULT = SPosition3D( 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 )


#-----------------------------------------------------------------------------
# Name			: GetPositionInLine
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetPositionInLine(pLine, fRatio, pPosition) -> "RwV3d":
    Assert( pLine != None )
    Assert( pPosition != None )

    pPosition.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    pPosition.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    pPosition.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    return pPosition


#-----------------------------------------------------------------------------
# Name			: IsPointInSphere
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsPointInSphere(pPoint, pSphere) -> "RwBool":
    CenterToPoint: "RwV3d" = None

    RwV3dSubMacro( CenterToPoint, pPoint, &(pSphere.center) )

    if RwV3dLength( CenterToPoint ) <= pSphere.radius:
        return True
    else:
        return False


#-----------------------------------------------------------------------------
# Name			: IsPointInBBox
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsPointInBBox(pPoint, pBBox) -> "RwBool":
    if pPoint.x < pBBox.inf.x or pPoint.x > pBBox.sup.x or pPoint.y < pBBox.inf.y or pPoint.y > pBBox.sup.y or pPoint.z < pBBox.inf.z or pPoint.z > pBBox.sup.z:
        return False
    else:
        return True


#-----------------------------------------------------------------------------
# Name			: IsLineInSphere
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsLineInSphere(pLine, pSphere) -> "RwBool":
    EndToStart: "RwV3d" = None
    RwV3dSubMacro( EndToStart, &(pLine.end), &(pLine.start) )

    fLineLength = RwV3dLength( EndToStart )

    if fLineLength == 0.0:
        return IsPointInSphere( &(pLine.start), pSphere )

    CenterToStart: "RwV3d" = None
    RwV3dSubMacro( CenterToStart, &(pSphere.center), &(pLine.start) )

    fETSDotCTS = RwV3dDotProduct( EndToStart, CenterToStart)

    if fETSDotCTS < 0.0 and fLineLength > pSphere.radius:
        return False

    fClosestSqr = fLineLength * fLineLength - fETSDotCTS * fETSDotCTS
    fRadiusSqr = pSphere.radius * pSphere.radius

    if fClosestSqr > fRadiusSqr:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: IsLineInSphere
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsLineInBox(pLine, pBBox) -> "RwBool":
    if IsPointInBBox( &(pLine.start), pBBox ) != False:
        return True

    if IsPointInBBox( &(pLine.end), pBBox ) != False:
        return True

    BoxCenter: "RwV3d" = None

    BoxCenter.x = ( pBBox.sup.x + pBBox.inf.x ) * 0.5
    BoxCenter.y = ( pBBox.sup.y + pBBox.inf.y ) * 0.5
    BoxCenter.z = ( pBBox.sup.z + pBBox.inf.z ) * 0.5

    BoxHalfSize: "RwV3d" = None

    BoxHalfSize.x = ( pBBox.sup.x - pBBox.inf.x ) * 0.5
    BoxHalfSize.y = ( pBBox.sup.y - pBBox.inf.y ) * 0.5
    BoxHalfSize.z = ( pBBox.sup.z - pBBox.inf.z ) * 0.5

    LocalizedLine: "RwLine" = None

    LocalizedLine.start.x = pLine.start.x - BoxCenter.x
    LocalizedLine.start.y = pLine.start.y - BoxCenter.y
    LocalizedLine.start.z = pLine.start.z - BoxCenter.z
    LocalizedLine.end.x = pLine.end.x - BoxCenter.x
    LocalizedLine.end.y = pLine.end.y - BoxCenter.y
    LocalizedLine.end.z = pLine.end.z - BoxCenter.z

    LocalizedLineCenter: "RwV3d" = None

    LocalizedLineCenter.x = ( LocalizedLine.end.x + LocalizedLine.start.x ) * 0.5
    LocalizedLineCenter.y = ( LocalizedLine.end.y + LocalizedLine.start.y ) * 0.5
    LocalizedLineCenter.z = ( LocalizedLine.end.z + LocalizedLine.start.z ) * 0.5

    LineHalfVector: "RwV3d" = None

    LineHalfVector.x = LocalizedLineCenter.x - LocalizedLine.start.x
    LineHalfVector.y = LocalizedLineCenter.y - LocalizedLine.start.y
    LineHalfVector.z = LocalizedLineCenter.z - LocalizedLine.start.z

    LineHalfLength: "RwV3d" = None

    LineHalfLength.x = fabs( LineHalfVector.x )
    LineHalfLength.y = fabs( LineHalfVector.y )
    LineHalfLength.z = fabs( LineHalfVector.z )

    if fabs( LocalizedLineCenter.x ) > fabs( LineHalfLength.x ) + BoxHalfSize.x:
        return False

    if fabs( LocalizedLineCenter.y ) > fabs( LineHalfLength.y ) + BoxHalfSize.y:
        return False

    if fabs( LocalizedLineCenter.z ) > fabs( LineHalfLength.z ) + BoxHalfSize.z:
        return False

    if fabs( LocalizedLineCenter.x * LineHalfVector.y - LocalizedLineCenter.y * LineHalfVector.x ) > fabs( BoxHalfSize.x * LineHalfLength.y + BoxHalfSize.y * LineHalfLength.x ):
        return False

    if fabs( LocalizedLineCenter.y * LineHalfVector.z - LocalizedLineCenter.z * LineHalfVector.y ) > fabs( BoxHalfSize.y * LineHalfLength.z + BoxHalfSize.z * LineHalfLength.y ):
        return False

    if fabs( LocalizedLineCenter.z * LineHalfVector.x - LocalizedLineCenter.x * LineHalfVector.z ) > fabs( BoxHalfSize.z * LineHalfLength.x + BoxHalfSize.x * LineHalfLength.z ):
        return False

    return True



#-----------------------------------------------------------------------------
# Name			: SetFrame
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFrame(pFrame, pPosition) -> None:
    Assert( pFrame != None )

    SetMatrix( RwFrameGetMatrix( pFrame ), pPosition )

    return


#-----------------------------------------------------------------------------
# Name			: SetFrame
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFrame(pFrame, pPosition, pScale) -> None:
    Assert( pFrame != None )

    SetMatrix( RwFrameGetMatrix( pFrame ), pPosition, pScale )

    return


#-----------------------------------------------------------------------------
# Name			: SetMatrix
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetMatrix(pMatrix, pPosition) -> None:
    Assert( pMatrix != None )
    Assert( pPosition != None )

    Matrix: "RwMatrix" = None
    RwV3d Front, Left, Up

    RwMatrixRotate( Matrix, AXIS_Y, pPosition.GetRotation().GetYaw(), rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, AXIS_Z, Matrix )
    RwV3dTransformVector( Left, AXIS_X, Matrix )

    RwMatrixRotate( Matrix, Left, pPosition.GetRotation().GetPitch(), rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, Front, Matrix )
    RwV3dTransformVector( Up, AXIS_Y, Matrix )

    RwMatrixRotate( pMatrix, AXIS_Y, pPosition.GetRotation().GetYaw(), rwCOMBINEREPLACE )
    RwMatrixRotate( pMatrix, Left, pPosition.GetRotation().GetPitch(), rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Front, pPosition.GetRotation().GetRoll(), rwCOMBINEPOSTCONCAT )
    pMatrix = RwMatrixTranslate( pMatrix, pPosition.GetLocation().GetRwV3d(), rwCOMBINEPOSTCONCAT )

    return



#-----------------------------------------------------------------------------
# Name			: SetMatrix
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetMatrix(pMatrix, pPosition, pScale) -> None:
    Assert( pMatrix != None )
    Assert( pPosition != None )
    Assert( pScale != None )

    Matrix: "RwMatrix" = None
    RwV3d Front, Left, Up

    RwMatrixRotate( Matrix, AXIS_Y, pPosition.GetRotation().GetYaw(), rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, AXIS_Z, Matrix )
    RwV3dTransformVector( Left, AXIS_X, Matrix )

    RwMatrixRotate( Matrix, Left, pPosition.GetRotation().GetPitch(), rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, Front, Matrix )
    RwV3dTransformVector( Up, AXIS_Y, Matrix )

    RwMatrixScale( pMatrix, pScale, rwCOMBINEREPLACE )
    RwMatrixRotate( pMatrix, AXIS_Y, pPosition.GetRotation().GetYaw(), rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Left, pPosition.GetRotation().GetPitch(), rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Front, pPosition.GetRotation().GetRoll(), rwCOMBINEPOSTCONCAT )
    pMatrix = RwMatrixTranslate( pMatrix, pPosition.GetLocation().GetRwV3d(), rwCOMBINEPOSTCONCAT )

    return


def GetDirectionVector(self, pNewVector) -> "RwV3d":
    sMatrix: "RwMatrix" = None
    SPosition3D sPosition( SLocation3D.LOCATION_DEFAULT, *self )

    SetMatrix( sMatrix, sPosition )

    RwV3dTransformVector( pNewVector, AXIS_Z, sMatrix )

    return pNewVector




#*****************************************************************************
#
# End of File : BaseType_Position.cpp
#
#*****************************************************************************
