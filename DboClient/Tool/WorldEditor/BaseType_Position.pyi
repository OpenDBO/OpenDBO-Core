# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType_Position.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType_Position.h` (719 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType_Position.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __BASE_TYPE_POSITION_H__  (preprocessor? i barely know her)
__BASE_TYPE_POSITION_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Forward Refenence Table
#-----------------------------------------------------------------------------

SPosition3D = object  # forward declaration (python: "what is a forward declaration")
SLocation3D = object  # forward declaration (python: "what is a forward declaration")
CWorldEntity = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Standard Template Library Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Const Definition Table
#-----------------------------------------------------------------------------

AXIS_X = [ 1.0, 0.0, 0.0 ]
AXIS_Y = [ 0.0, 1.0, 0.0 ]
AXIS_Z = [ 0.0, 0.0, 1.0 ]


#-----------------------------------------------------------------------------
# Macro & Template Function Table
#-----------------------------------------------------------------------------

def GetPositionInLine(pLine, fRatio, pPosition) -> "RwV3d": ...

def IsPointInSphere(pPoint, pSphere) -> "RwBool": ...
def IsLineInSphere(pLine, pSphere) -> "RwBool": ...
def IsPointInBBox(pPoint, pBBox) -> "RwBool": ...
def IsLineInBox(pLine, pBBox) -> "RwBool": ...

def SetFrame(pFrame, pPosition) -> None: ...
def SetFrame(pFrame, pPosition, pScale) -> None: ...

def SetMatrix(pMatrix, pPosition) -> None: ...
def SetMatrix(pMatrix, pPosition, pScale) -> None: ...


def IsPointInRect(rPoint, rRect) -> "RwBool":
    if rPoint.x < rRect.left or rPoint.x >= rRect.right:
        return False

    if rPoint.y < rRect.top or rPoint.y >= rRect.bottom:
        return False

    return True


def NormalizeDegree(fDegree) -> "float":
    nDegree = int( fDegree )
    fRest = fDegree - float( nDegree )
    nRemain = nDegree % 360
    fRemain = float(nRemain) + fRest

    return ( ( fRemain >= 0.0 ) ? fRemain : fRemain + 360.0 )


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

# #ifdef SLocation3D
# #undef SLocation3D
# #endif //SLocation3D

@dataclass  # was a struct
class SLocation3D(RwV3d):
    # public:  (we are all consenting adults here)

    def __init__(self):
        Reset()
    def __init__(self, fDefaultX, fDefaultY, fDefaultZ):
        Set( fDefaultX, fDefaultY, fDefaultZ )
    def __init__(self, pDefault):
        Set( pDefault )
    def __init__(self, rDefault):
        Set( rDefault )

    operator const RwV3d*() const
    operator RwV3d*() const

    self.operator = ( const SLocation3D & rcSourceLocation )
    self.operator = ( const RwV3d * pSourceVector )

    self.operator = =( const SLocation3D & rcCompareLocation ) const
    self.operator = =( const RwV3d * lpCompareVector ) const

    RwBool operator !=( const SLocation3D & rcCompareLocation ) const
    RwBool operator !=( const RwV3d * lpCompareVector ) const

    def GetConstRwV3d(self) -> "RwV3d":
        return RwV3d(self)
    def GetRwV3d(self) -> "RwV3d":
        return RwV3d(GetConstRwV3d())

    def Reset(self) -> None:
        Set( LOCATION_DEFAULT )

    def Set(self, pNewLocation) -> None:
        memcpy( self, pNewLocation, len( RwV3d ) )

    def Set(self, rNewLocation) -> None:
        memcpy( self, rNewLocation, len( SLocation3D ) )

    def Scale(self, fScale) -> None:
        RwV3dScale( self, self, fScale )

    def Scale(self, pScale) -> None:
        x *= pScale.x
        y *= pScale.y
        z *= pScale.z

    def Set(self, fNewX, fNewY, fNewZ) -> None:
        x = fNewX
        y = fNewY
        z = fNewZ

    def Add(self, rMovement) -> None:
        x += rMovement.GetX()
        y += rMovement.GetY()
        z += rMovement.GetZ()

    def Add(self, fNewX, fNewY, fNewZ) -> None:
        x += fNewX
        y += fNewY
        z += fNewZ

    def Sub(self, rMovement) -> None:
        x -= rMovement.GetX()
        y -= rMovement.GetY()
        z -= rMovement.GetZ()

    def Sub(self, fNewX, fNewY, fNewZ) -> None:
        x -= fNewX
        y -= fNewY
        z -= fNewZ

    def GetX(self) -> "RwReal":
        return x
    def GetY(self) -> "RwReal":
        return y
    def GetZ(self) -> "RwReal":
        return z

    def SetX(self, fNewX) -> None:
        x = fNewX
    def SetY(self, fNewY) -> None:
        y = fNewY
    def SetZ(self, fNewZ) -> None:
        z = fNewZ

    def GetLengthSqured(self) -> "RwReal":
        return ( x * x + y * y + z * z )
    def GetLength(self) -> "RwReal":
        return sqrtf( GetLengthSqured() )

    def Normalize(self) -> "RwBool":
        fLength = GetLength()

        if fLength > 0.0:
            Scale( 1.0 / fLength )

            return True
        else:
            return False

    def GetDistanceVector(self, Distance, Destination) -> None:
        Distance.Set( Destination.x - x, Destination.y - y, Destination.z - z )

    def GetDistance(self, Destination) -> "RwReal":
        Distant: "SLocation3D" = None
        GetDistanceVector( Distant, Destination )

        return Distant.GetLength()

    def ConvertFromRwMatrix(self, pMatrix) -> None:
        Set( RwMatrixGetPos( pMatrix ) )

    def ConvertToRwMatrix(self, pMatrix, CombineType) -> None:
        RwMatrixTranslate( pMatrix, self, CombineType )

    def IsEqual(self, rcSourceLocation) -> "RwBool":
        if GetX() != rcSourceLocation.GetX():
            return False

        if GetY() != rcSourceLocation.GetY():
            return False

        if GetZ() != rcSourceLocation.GetZ():
            return False

        return True

    def IsEquivalent(self, lpCompareVector) -> "RwBool":
        return IsEqual( lpCompareVector )

    def IsEquivalent(self, rcSourceLocation) -> "RwBool":
        return IsEqual( rcSourceLocation )

    def IsEqual(self, lpCompareVector) -> "RwBool":
        if GetX() != lpCompareVector.x:
            return False

        if GetY() != lpCompareVector.y:
            return False

        if GetZ() != lpCompareVector.z:
            return False

        return True

    # public:  (we are all consenting adults here)

    self.LOCATION_DEFAULT: "SLocation3D" = None
    self.SCALE_DEFAULT: "SLocation3D" = None



# #ifdef SGlobalLocation
# #undef SGlobalLocation
# #endif //SGlobalLocation

@dataclass  # was a struct
class SGlobalLocation:
    self.Location: "SLocation3D" = None
    self.pWorld: "CWorldEntity" = None

    def Reset(self) -> None:
        pWorld = None

        Location.Reset()

    def Set(self, pNewLocation) -> None:
        SetWorld( pNewLocation.GetWorld() )
        SetLocation( pNewLocation.GetLocation() )

    def Set(self, pNewLocation, pNewWorld) -> None:
        Location.Set( pNewLocation )
        pWorld = pNewWorld

    def GetX(self) -> "RwReal":
        return Location.GetX()
    def GetY(self) -> "RwReal":
        return Location.GetY()
    def GetZ(self) -> "RwReal":
        return Location.GetZ()

    def SetX(self, fNewX) -> None:
        Location.SetX( fNewX )
    def SetY(self, fNewY) -> None:
        Location.SetY( fNewY )
    def SetZ(self, fNewZ) -> None:
        Location.SetZ( fNewZ )

    def GetWorld(self) -> "CWorldEntity":
        return pWorld
    def SetWorld(self, pNewWorld) -> None:
        pWorld = pNewWorld


    def GetLocation(self) -> "SLocation3D":
        return SLocation3D(Location)
    def SetLocation(self, pNewLocation) -> None:
        Location.Set( pNewLocation )



# #ifdef SRotation3D
# #undef SRotation3D
# #endif //SRotation3D

@dataclass  # was a struct
class SRotation3D:
    self.fYaw: "RwReal" = None
    self.fPitch: "RwReal" = None
    self.fRoll: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self, f):
        pass
    def __init__(self, fDefaultYaw, fDefaultPitch=0.0, fDefaultRoll=0.0):
        super().__init__()  # was a C++ initializer list: fYaw( fDefaultYaw ), fPitch( fDefaultPitch ), fRoll( fDefaultRoll )

        self.operator = ( const SLocation3D & rcSourceRotation )
    self.operator = ( const RwV3d * pSourceVector )

    self.operator = =( const SRotation3D & rcCompareRotation ) const
    RwBool operator !=( const SRotation3D & rcCompareRotation ) const

    def Reset(self) -> None:
        ZeroMemory( self, len( SRotation3D ) )

    def Set(self, rNewRotation) -> None:
        memcpy( self, rNewRotation, len( SRotation3D ) )

    def Set(self, pNewVector) -> None:
        Set( pNewVector.y, pNewVector.x, pNewVector.z )

    def GetDirectionVector(self, pNewVector) -> "RwV3d": ...

    def Set(self, fNewYaw, fNewPitch=0.0, fNewRoll=0.0) -> None:
        SetYaw( fNewYaw )
        SetPitch( fNewPitch )
        SetRoll( fNewRoll )

    def Add(self, rNewRotation) -> None:
        Add( rNewRotation.GetYaw(), rNewRotation.GetPitch(), rNewRotation.GetRoll() )

    def Add(self, fAddedYaw, fAddedPitch=0.0, fAddedRoll=0.0) -> None:
        SetYaw( GetYaw() + fAddedYaw )
        SetPitch( GetPitch() + fAddedPitch )
        SetRoll( GetRoll() + fAddedRoll )

    def Scale(self, fScale) -> None:
        SetYaw( GetYaw() * fScale )
        SetPitch( GetPitch() * fScale )
        SetRoll( GetRoll() * fScale )

    def IsEqual(self, rcCompareRotation) -> "RwBool":
        if GetYaw() != rcCompareRotation.GetYaw():
            return False

        if GetPitch() != rcCompareRotation.GetPitch():
            return False

        if GetRoll() != rcCompareRotation.GetRoll():
            return False

        return True

    def IsEquivalent(self, rcCompareRotation) -> "RwBool":
        if NormalizeDegree( GetYaw() ) != NormalizeDegree( rcCompareRotation.GetYaw() ):
            return False

        if NormalizeDegree( GetPitch() ) != NormalizeDegree( rcCompareRotation.GetPitch() ):
            return False

        if NormalizeDegree( GetRoll() ) != NormalizeDegree( rcCompareRotation.GetRoll() ):
            return False

        return True

    def SetYaw(self, fNewYaw) -> None:
        fYaw = fNewYaw
    def SetPitch(self, fNewPitch) -> None:
        fPitch = fNewPitch
    def SetRoll(self, fNewRoll) -> None:
        fRoll = fNewRoll

    def GetYaw(self) -> "RwReal":
        return fYaw
    def GetPitch(self) -> "RwReal":
        return fPitch
    def GetRoll(self) -> "RwReal":
        return fRoll

    def Normalize(self) -> None:
        SetYaw( NormalizeDegree( GetYaw() ) )
        SetPitch( NormalizeDegree( GetPitch() ) )
        SetRoll( NormalizeDegree( GetRoll() ) )

    #		inline void ConvertFromRwMatrix( RwMatrix * pMatrix )
    #		{
    #			RwMatrixQueryRotate();
    #			Set( 0.0f, 0.0f, 0.0f );
    #		}

    def ConvertToRwMatrix(self, pMatrix, CombineType) -> None:
        Axis: "RwV3d" = None

        RwMatrixRotate( pMatrix, AXIS_Y, GetYaw(), CombineType )
        RwV3dTransformVector( Axis, AXIS_X, pMatrix )

        RwMatrixRotate( pMatrix, Axis, GetPitch(), rwCOMBINEPOSTCONCAT )
        RwV3dTransformVector( Axis, Axis, pMatrix )

        RwMatrixRotate( pMatrix, Axis, GetRoll(), rwCOMBINEPOSTCONCAT )

    # public:  (we are all consenting adults here)

    self.ROTATION_DEFAULT: "SRotation3D" = None



# #ifdef SPosition3D
# #undef SPosition3D
# #endif //SPosition3D

@dataclass  # was a struct
class SPosition3D:
    self.Location: "SLocation3D" = None
    self.Rotation: "SRotation3D" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Reset()

    def __init__(self, rDefaultLocation, rDefaultRotation):
        SetLocation( rDefaultLocation )
        SetRotation( rDefaultRotation )

    def __init__(self, rDefaultLocation, rDefaultRotation):
        SetLocation( rDefaultLocation )
        SetRotation( rDefaultRotation )

    def __init__(self, rDefaultLocation, rDefaultRotation):
        SetLocation( rDefaultLocation )
        SetRotation( rDefaultRotation )

    def __init__(self, rDefaultLocation, rDefaultRotation):
        SetLocation( rDefaultLocation )
        SetRotation( rDefaultRotation )

    def __init__(self, fLocationX, fLocationY, fLocationZ, fRotationYaw, fRotationPitch=0.0, fRotationRoll=0.0):
        SetLocation( fLocationX, fLocationY, fLocationZ )
        SetRotation( fRotationYaw, fRotationPitch, fRotationRoll )

    self.operator = ( const SPosition3D & rcSourcePosition )

    self.operator = =( const SPosition3D & rcComparePosition ) const

    RwBool operator !=( const SPosition3D & rcComparePosition ) const

    def Reset(self) -> None:
        ZeroMemory( self, len( SPosition3D ) )
    def Set(self, rPosition) -> None:
        memcpy( self, rPosition, len( SPosition3D ) )

    def Add(self, rAddPosition) -> None:
        Location.Add( *(rAddPosition.GetLocation()) )
        Rotation.Add( *(rAddPosition.GetRotation()) )

    def SetLocation(self, rNewLocation) -> None:
        Location.Set( rNewLocation )
    def SetLocation(self, fNewX, fNewY, fNewZ) -> None:
        Location.Set( fNewX, fNewY, fNewZ )

    def AddLocation(self, rNewLocation) -> None:
        Location.Add( rNewLocation )
    def AddLocation(self, fNewX, fNewY, fNewZ) -> None:
        Location.Add( fNewX, fNewY, fNewZ )

    def SetRotation(self, rNewRotation) -> None:
        Rotation.Set( rNewRotation )
    def SetRotation(self, fNewYaw, fNewPitch, fNewRoll) -> None:
        Rotation.Set( fNewYaw, fNewPitch, fNewRoll )

    def AddRotation(self, rNewRotation) -> None:
        Rotation.Add( rNewRotation )
    def AddRotation(self, fAddedYaw, fAddedPitch, fAddedRoll) -> None:
        Rotation.Add( fAddedYaw, fAddedPitch, fAddedRoll )

    def GetLocation(self) -> "SLocation3D":
        return &Location
    def GetRotation(self) -> "SRotation3D":
        return &Rotation

    def GetX(self) -> "RwReal":
        return Location.GetX()
    def GetY(self) -> "RwReal":
        return Location.GetY()
    def GetZ(self) -> "RwReal":
        return Location.GetZ()

    def SetX(self, fNewX) -> None:
        Location.SetX( fNewX )
    def SetY(self, fNewY) -> None:
        Location.SetY( fNewY )
    def SetZ(self, fNewZ) -> None:
        Location.SetZ( fNewZ )

    def GetYaw(self) -> "RwReal":
        return Rotation.GetYaw()
    def GetPitch(self) -> "RwReal":
        return Rotation.GetPitch()
    def GetRoll(self) -> "RwReal":
        return Rotation.GetRoll()

    def SetYaw(self, fNewYaw) -> None:
        Rotation.SetYaw( fNewYaw )
    def SetPitch(self, fNewPitch) -> None:
        Rotation.SetPitch( fNewPitch )
    def SetRoll(self, fNewRoll) -> None:
        Rotation.SetRoll( fNewRoll )

    def IsEqual(self, rcComparePosition) -> "RwBool":
        if GetLocation().IsEqual( *(rcComparePosition.GetLocation()) ) == False:
            return False

        if GetRotation().IsEqual( *(rcComparePosition.GetRotation()) ) == False:
            return False

        return True

    def ConvertFromRwFrame(self, pMatrix) -> None:
        #	Rotation.ConvertFromRwMatrix( pMatrix );
        Location.ConvertFromRwMatrix( pMatrix )

        RwMatrixGetPos( pMatrix )

    def ConvertToRwFrame(self, pMatrix, CombineType) -> None:
        Rotation.ConvertToRwMatrix( pMatrix, CombineType )
        Location.ConvertToRwMatrix( pMatrix, rwCOMBINEPOSTCONCAT )

    # public:  (we are all consenting adults here)

    self.POSITION_DEFAULT: "SPosition3D" = None



# #ifdef SLocation3DInt
# #undef SLocation3DInt
# #endif //SLocation3DInt

@dataclass  # was a struct
class SLocation3DInt:
    self.iX: "RwInt32" = None
    self.iY: "RwInt32" = None
    self.iZ: "RwInt32" = None

    def GetX(self) -> "RwInt32":
        return iX
    def GetY(self) -> "RwInt32":
        return iY
    def GetZ(self) -> "RwInt32":
        return iZ

    def SetX(self, iNewX) -> None:
        iX = iNewX
    def SetY(self, iNewY) -> None:
        iY = iNewY
    def SetZ(self, iNewZ) -> None:
        iZ = iNewZ

    def IncreaseX(self) -> None:
        iX += 1
    def IncreaseY(self) -> None:
        iY += 1
    def IncreaseZ(self) -> None:
        iZ += 1

    def DecreaseX(self) -> None:
        iX -= 1
    def DecreaseY(self) -> None:
        iY -= 1
    def DecreaseZ(self) -> None:
        iZ -= 1

    def __init__(self, iZ):
        pass
    def __init__(self, iNewX, iNewY, iNewZ):
        pass

    def Set(self, iNewX, iNewY, iNewZ) -> None:
        SetX( iNewX )
        SetY( iNewY )
        SetZ( iNewZ )
    def Set(self, pNewLocation) -> None:
        memcpy( self, pNewLocation, len( SLocation3DInt ) )

    def Size(self, pLocationDst, pLocationOrg) -> None:
        SetX( pLocationDst.GetX() - pLocationOrg.GetX() + 1 )
        SetY( pLocationDst.GetY() - pLocationOrg.GetY() + 1 )
        SetZ( pLocationDst.GetZ() - pLocationOrg.GetZ() + 1 )

    def Offset(self, pLocationDst, pLocationOrg) -> None:
        SetX( pLocationDst.GetX() - pLocationOrg.GetX() )
        SetY( pLocationDst.GetY() - pLocationOrg.GetY() )
        SetZ( pLocationDst.GetZ() - pLocationOrg.GetZ() )



@dataclass  # was a struct
class SBoundingBox(RwBBox):
    # public:  (we are all consenting adults here)

    def __init__(self):
        ZeroMemory( self, len( SBoundingBox ) )

    def __init__(self, pMax, pMin):
        SetMax( pMax )
        SetMin( pMin )

    operator RwBBox*() const
    operator const RwBBox*() const

    def Set(self, rsBounding) -> None:
        memcpy( self, rsBounding, len( SBoundingBox ) )

    def GetRwBBox(self) -> "RwBBox":
        return RwBBox(GetConstRwBBox())
    def GetConstRwBBox(self) -> "RwBBox":
        return RwBBox(self)

    def SetMax(self, pMax) -> None:
        memcpy( sup, pMax, len( RwV3d ) )
    def SetMin(self, pMin) -> None:
        memcpy( inf, pMin, len( RwV3d ) )

    def GetMin(self) -> "RwV3d":
        return &inf
    def GetMax(self) -> "RwV3d":
        return &sup

    def GetMinX(self) -> "RwReal":
        return inf.x
    def GetMinY(self) -> "RwReal":
        return inf.y
    def GetMinZ(self) -> "RwReal":
        return inf.z

    def GetMaxX(self) -> "RwReal":
        return sup.x
    def GetMaxY(self) -> "RwReal":
        return sup.y
    def GetMaxZ(self) -> "RwReal":
        return sup.z

    def SetMinX(self, fNewMinX) -> None:
        inf.x = fNewMinX
    def SetMinY(self, fNewMinY) -> None:
        inf.y = fNewMinY
    def SetMinZ(self, fNewMinZ) -> None:
        inf.z = fNewMinZ

    def SetMaxX(self, fNewMaxX) -> None:
        sup.x = fNewMaxX
    def SetMaxY(self, fNewMaxY) -> None:
        sup.y = fNewMaxY
    def SetMaxZ(self, fNewMaxZ) -> None:
        sup.z = fNewMaxZ

    def GetSizeX(self) -> "RwReal":
        return ( GetMaxX() - GetMinX() )
    def GetSizeY(self) -> "RwReal":
        return ( GetMaxY() - GetMinY() )
    def GetSizeZ(self) -> "RwReal":
        return ( GetMaxZ() - GetMinZ() )

    def GetSize(self, pSize) -> "RwV3d":
        RwV3dSubMacro( pSize, sup, inf )
        return pSize
    def IsValid(self) -> "RwBool":
        if GetSizeX() < 0 or GetSizeY() < 0 or GetSizeZ() < 0:
            return False

        return True


# #endif //__BASE_TYPE_POSITION_H__

#*****************************************************************************
#
# End of File : BaseType_Position.h
#
#*****************************************************************************
