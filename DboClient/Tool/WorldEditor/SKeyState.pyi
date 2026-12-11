# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/SKeyState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/SKeyState.h` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : SKeyState.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __S_KEY_STATE_H__  (preprocessor? i barely know her)
__S_KEY_STATE_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : SDragState
# Desc       :
# Author     :
#=============================================================================

@dataclass  # was a struct
class SDragState:
    self.PositionBegin: "RwV2d" = None
    self.PositionPrev: "RwV2d" = None
    self.PositionEnd: "RwV2d" = None
    self.bInDrag: "RwBool" = None

    def __init__(self):
        Reset()
    def __init__(self, pPositionBegin):
        SetBegin( pPositionBegin )

    def Reset(self) -> None:
        ZeroMemory( self, len( SDragState ) )
    def SetBegin(self, pPositionBegin, bBegin=True) -> None:
        memcpy( PositionBegin, pPositionBegin, len( RwV2d ) )
        memcpy( PositionEnd, pPositionBegin, len( RwV2d ) )
        memcpy( PositionPrev, pPositionBegin, len( RwV2d ) )
        bInDrag = bBegin

    def SetEnd(self, pPositionEnd, bEnd=True) -> None:
        memcpy( PositionPrev, PositionEnd, len( RwV2d ) )
        memcpy( PositionEnd, pPositionEnd, len( RwV2d ) )
        bInDrag = not bEnd

    def GetDifference(self, pDifference) -> "RwV2d":
        RwV2dSub( pDifference, PositionEnd, PositionPrev )
        return pDifference
    def GetOffset(self, pDifference) -> "RwV2d":
        RwV2dSub( pDifference, PositionEnd, PositionBegin )
        return pDifference



#=============================================================================
# Name       : SKeyState
# Desc       :
# Author     :
#=============================================================================

@dataclass  # was a struct
class SKeyState:
    self.bCurrentPressed: "RwBool" = None
    self.bPrevPressed: "RwBool" = None
    self.bEnabled: "RwBool" = None
    self.iVirtualKeyCode: "RwInt32" = None

    def __init__(self, FALSE):
        Reset()
    def __init__(self, TRUE):
        Reset()

    def Reset(self) -> None:
        bCurrentPressed = False
        bPrevPressed = False

    def Enable(self) -> None:
        if bEnabled == False:
            GetAsyncKeyState( iVirtualKeyCode )
            Reset()
            bEnabled = True

    def Disable(self) -> None:
        if bEnabled != False:
            bPrevPressed = bCurrentPressed = GetAsyncKeyState( iVirtualKeyCode )
            Reset()
            bEnabled = False

    def IsEnabled(self) -> "RwBool":
        return bEnabled

    def Update(self) -> None:
        if IsEnabled() == False:
            return

        bPrevPressed = bCurrentPressed

        iAsyncKeyState = GetAsyncKeyState( iVirtualKeyCode )

        if iAsyncKeyState & BIT_FLAG_MSB_32:
            bCurrentPressed = True
        else:
            bCurrentPressed = False

    def PostUpdate(self) -> None:
        pass
    def IsPressed(self) -> "RwBool":
        return bCurrentPressed
    def IsDown(self) -> "RwBool":
        if bPrevPressed != False:
            return False

        return bCurrentPressed

    def IsUp(self) -> "RwBool":
        if bCurrentPressed != False:
            return False

        return bPrevPressed



#=============================================================================
# Name       : SMouseState
# Desc       :
# Author     :
#=============================================================================

@dataclass  # was a struct
class SMouseState:
    self.Position: "RwV2d" = None
    self.iWheel: "RwInt32" = None
    self.iWheelDiffernce: "RwInt32" = None
    self.bInClient: "RwBool" = None

    self.bDraggingLeft: "RwBool" = None
    self.bDraggingRight: "RwBool" = None

    self.DragLeft: "SDragState" = None
    self.DragRight: "SDragState" = None

    def IsInClient(self) -> "RwBool":
        return bInClient

    def __init__(self):
        Reset()

    def Reset(self) -> None:
        ZeroMemory( self, len( SMouseState ) )

    def Update(self, hWnd) -> None:
        Point: "POINT" = None
        Rect: "RECT" = None

        GetCursorPos( Point )
        GetClientRect( hWnd, Rect )

        bInClient = IsPointInRect( Point, Rect )

        if bInClient != False:
            ScreenToClient( hWnd, Point )

            Position.x = Point.x
            Position.y = Point.y

    def PostUpdate(self) -> None:
        iWheelDiffernce = 0

    def UpdateWheel(self, iDelta) -> None:
        iWheelDiffernce = iDelta
        iWheel += iDelta

    def GetPosition(self) -> "RwV2d":
        return &Position
    def GetPosition(self, pPosition) -> "RwV2d":
        memcpy( pPosition, Position, len( RwV2d ) )
        return pPosition

    def GetWheel(self) -> "RwInt32":
        return iWheel
    def GetWheelDiffence(self) -> "RwInt32":
        return iWheelDiffernce
    def SetWheel(self, iNewWheel) -> None:
        iWheel = iNewWheel

    def BeginDragLeft(self) -> None:
        bDraggingLeft = True
        DragLeft.SetBegin( GetPosition() )
    def InDragLeft(self) -> None:
        bDraggingLeft = True
        DragLeft.SetEnd( GetPosition() )
    def EndDragLeft(self) -> None:
        bDraggingLeft = False
        DragLeft.SetEnd( GetPosition() )
    def IsDraggingLeft(self) -> "RwBool":
        return bDraggingLeft
    def GetDifferenceLeft(self, pDifference) -> None:
        DragLeft.GetDifference( pDifference )

    def BeginDragRight(self) -> None:
        bDraggingRight = True
        DragLeft.SetBegin( GetPosition() )
    def InDragRight(self) -> None:
        bDraggingRight = True
        DragLeft.SetEnd( GetPosition() )
    def EndDragRight(self) -> None:
        bDraggingRight = False
        DragLeft.SetEnd( GetPosition() )
    def IsDraggingRight(self) -> "RwBool":
        return bDraggingRight
    def GetDifferenceRight(self, pDifference) -> None:
        DragLeft.GetDifference( pDifference )



#=============================================================================
# End of Class : SKeyState
#=============================================================================

# #endif //__S_KEY_STATE_H__

#*****************************************************************************
#
# End of File : SKeyState.h
#
#*****************************************************************************
