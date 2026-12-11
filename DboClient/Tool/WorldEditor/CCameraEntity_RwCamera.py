# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntity_RwCamera.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntity_RwCamera.cpp` (268 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CCameraEntity_RwCamera.cpp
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

from CCameraEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Clear
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clear(self) -> "RwBool":
    return ( RwCameraClear( GetRwCamera(), GetBackgroundColor().GetRwRGBA(), rwCAMERACLEARZ | rwCAMERACLEARIMAGE ) != None )


#-----------------------------------------------------------------------------
# Name			: ShowRaster
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ShowRaster(self, iFlags) -> "RwBool":
    return ( RwCameraShowRaster( GetRwCamera(), m_hWnd, iFlags ) != None )


#-----------------------------------------------------------------------------
# Name			: BeginUpdate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def BeginUpdate(self) -> "RwBool":
    Assert( GetRwCamera() != None )

    return ( RwCameraBeginUpdate( GetRwCamera() ) != None )


#-----------------------------------------------------------------------------
# Name			: EndUpdate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EndUpdate(self) -> "RwBool":
    Assert( GetRwCamera() != None )

    return ( RwCameraEndUpdate( GetRwCamera() ) != None )


#-----------------------------------------------------------------------------
# Name			: SetFogDistance
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFogDistance(self, fDistance) -> "RwBool":
    RwCameraSetFogDistance( GetRwCamera(), fDistance )

    return True


#-----------------------------------------------------------------------------
# Name			: SetRaster
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRaster(self, pRasterInfo) -> None:
    Assert( pRasterInfo != None )

    RwCameraSetRaster( GetRwCamera(), RwRasterCreate( pRasterInfo.GetWidth(), pRasterInfo.GetHeight(), 0, rwRASTERTYPECAMERA ) )

    if pRasterInfo.HasZBuffer() != False:
        RwCameraSetZRaster( GetRwCamera(), RwRasterCreate( pRasterInfo.GetWidth(), pRasterInfo.GetHeight(), 0, rwRASTERTYPEZBUFFER ) )

    return


#-----------------------------------------------------------------------------
# Name			: SetClipPlane
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetClipPlane(self, pClipPlane) -> None:
    Assert( pClipPlane != None )

    RwCameraSetNearClipPlane( GetRwCamera(), pClipPlane.GetNear() )
    RwCameraSetFarClipPlane( GetRwCamera(), pClipPlane.GetFar() )

    return


#-----------------------------------------------------------------------------
# Name			: SetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRwFrame(self, pRwFrame) -> None:
    if GetRwCamera() == None:
        return

    RwCameraSetFrame( GetRwCamera(), RwFrame(pRwFrame) )

    return


#-----------------------------------------------------------------------------
# Name			: GetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRwFrame(self) -> "RwFrame":
    if GetRwCamera() == None:
        return None

    return RwCameraGetFrame( GetRwCamera() )


#-----------------------------------------------------------------------------
# Name			: GetRay
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRay(self, pScreenPosition, pRay) -> "RwBool":
    if GetRwCamera() == None:
        return False

    RwCameraCalcPixelRay( GetRwCamera(), pRay, pScreenPosition )

    return True


#-----------------------------------------------------------------------------
# Name			: SetFov
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFov(self, fFov, fAspect) -> "RwBool":
    GetCameraProperty().SetFov( fFov )

    fFovRadianY = fFov * rwPI / 360.0

    Aspect: "RwV2d" = None

    Aspect.x = tanf( fFovRadianY )
    Aspect.y = Aspect.x / fAspect

    RwCameraSetViewWindow( GetRwCamera(), Aspect )

    return True


#-----------------------------------------------------------------------------
# Name			: Resize
# Desc			: Follows the size of the view, as the engine camera does (CNtlCamera::SetCameraResize):
#				  the camera rasters of the D3D9 driver are views of the back buffer, so only their size changes
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Resize(self, iWidth, iHeight) -> "RwBool":
    if GetRwCamera() == None or iWidth <= 0 or iHeight <= 0:
        return False

    pRaster = RwCameraGetRaster( GetRwCamera() )
    if pRaster != None:
        pRaster.width = iWidth
        pRaster.height = iHeight

    pZRaster = RwCameraGetZRaster( GetRwCamera() )
    if pZRaster != None:
        pZRaster.width = iWidth
        pZRaster.height = iHeight

    SRasterInfo sRasterInfo( iWidth, iHeight, GetCameraProperty().GetRasterInfo().HasZBuffer() )
    GetCameraProperty().SetRasterInfo( sRasterInfo )

    return SetFov( GetCameraProperty().GetFov(), RwReal( iWidth ) / RwReal( iHeight ) )


#*****************************************************************************
#
# End of File : CCameraEntity_RwCamera.cpp
#
#*****************************************************************************
