# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType_Color.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType_Color.h` (374 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType_Color.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __BASE_TYPE_COLOR_H__  (preprocessor? i barely know her)
__BASE_TYPE_COLOR_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Forward Refenence Table
#-----------------------------------------------------------------------------

SColorInt = object  # forward declaration (python: "what is a forward declaration")
SColorFloat = object  # forward declaration (python: "what is a forward declaration")

#-----------------------------------------------------------------------------
# Standard Template Library Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Const Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

@dataclass  # was a struct
class SColorInt(RwRGBA):
    def __init__(self):
        Reset()
    def __init__(self, iRed, iGreen, iBlue, iAlpha):
        Set( iRed, iGreen, iBlue, iAlpha )
    def __init__(self, rDefault):
        Set( rDefault )
    def __init__(self, rDefault):
        Set( rDefault )

    self.operator = ( const SColorInt & rcSourceColor )
    self.operator = ( const RwRGBA * pSourceColor )

    self.operator = =( const SColorInt & rcCompareColor ) const
    self.operator = =( const RwRGBA * pCompareColor ) const

    RwBool operator !=( const SColorInt & rcCompareColor ) const
    RwBool operator !=( const RwRGBA * pCompareColor ) const

    operator const RwRGBA*() const
    operator RwRGBA*() const

    def GetConstRwRGBA(self) -> "RwRGBA":
        return RwRGBA(self)
    def GetRwRGBA(self) -> "RwRGBA":
        return RwRGBA(GetConstRwRGBA())

    def Reset(self) -> None:
        ZeroMemory( self, len( SColorInt ) )

    def Set(self, pNewColor) -> None:
        memcpy( self, pNewColor, len( RwRGBA ) )

    def Set(self, rNewColor) -> None:
        memcpy( self, rNewColor, len( SColorInt ) )

    def Set(self, iRed, iGreen, iBlue, iAlpha) -> None:
        SetRed( iRed )
        SetGreen( iGreen )
        SetBlue( iBlue )
        SetAlpha( iAlpha )

    def IsEqual(self, rcCompareColor) -> "RwBool":
        if GetRed() != rcCompareColor.GetRed():
            return False

        if GetGreen() != rcCompareColor.GetGreen():
            return False

        if GetBlue() != rcCompareColor.GetBlue():
            return False

        if GetAlpha() != rcCompareColor.GetAlpha():
            return False

        return True

    def IsEqual(self, pNewColor) -> "RwBool":
        if GetRed() != pNewColor.red:
            return False

        if GetGreen() != pNewColor.green:
            return False

        if GetBlue() != pNewColor.blue:
            return False

        if GetAlpha() != pNewColor.alpha:
            return False

        return True

    def IsValid(self) -> "RwBool":
        return True

    def GetRed(self) -> "RwUInt8":
        return RwRGBA.red
    def GetGreen(self) -> "RwUInt8":
        return RwRGBA.green
    def GetBlue(self) -> "RwUInt8":
        return RwRGBA.blue
    def GetAlpha(self) -> "RwUInt8":
        return RwRGBA.alpha

    def SetRed(self, iRed) -> None:
        RwRGBA.red = iRed
    def SetGreen(self, iGreen) -> None:
        RwRGBA.green = iGreen
    def SetBlue(self, iBlue) -> None:
        RwRGBA.blue = iBlue
    def SetAlpha(self, iAlpha) -> None:
        RwRGBA.alpha = iAlpha

    def ConvertFromFloat(self, pColorFloat) -> None: ...
    def ConvertToFloat(self, pColorFloat) -> None: ...

    def ConvertToUInt32(self) -> "RwUInt32":
        iColor = GetAlpha() << 24 | GetRed() << 16 | GetGreen() << 8 | GetBlue()

        return iColor

    def ConverFromDWORD(self, iColor) -> None:
        SetBlue( iColor & 0xFF )
        iColor >>= 8
        SetGreen( iColor & 0xFF )
        iColor >>= 8
        SetRed( iColor & 0xFF )
        iColor >>= 8
        SetAlpha( iColor & 0xFF )

    # public:  (we are all consenting adults here)

    self.COLOR_BLANK: "SColorInt" = None
    self.COLOR_BLACK: "SColorInt" = None
    self.COLOR_WHITE: "SColorInt" = None
    self.COLOR_RED: "SColorInt" = None
    self.COLOR_GREEN: "SColorInt" = None
    self.COLOR_BLUE: "SColorInt" = None



@dataclass  # was a struct
class SColorFloat(RwRGBAReal):
    def __init__(self):
        Reset()
    def __init__(self, fRed, fGreen, fBlue, fAlpha):
        Set( fRed, fGreen, fBlue, fAlpha )
    def __init__(self, rDefault):
        Set( rDefault )
    def __init__(self, rDefault):
        Set( rDefault )

    self.operator = ( const SColorFloat & rcSourceColor )
    self.operator = ( const RwRGBAReal * pSourceColor )

    self.operator = =( const SColorFloat & rcCompareColor ) const
    self.operator = =( const RwRGBAReal * pCompareColor ) const

    RwBool operator !=( const SColorFloat & rcCompareColor ) const
    RwBool operator !=( const RwRGBAReal * pCompareColor ) const

    operator const RwRGBAReal*() const
    operator RwRGBAReal*() const

    def GetConstRwRGBAReal(self) -> "RwRGBAReal":
        return RwRGBAReal(self)
    def GetRwRGBAReal(self) -> "RwRGBAReal":
        return RwRGBAReal(GetConstRwRGBAReal())

    def Reset(self) -> None:
        ZeroMemory( self, len( SColorFloat ) )

    def Set(self, pNewColor) -> None:
        memcpy( self, pNewColor, len( RwRGBAReal ) )

    def Set(self, rNewColor) -> None:
        memcpy( self, rNewColor, len( SColorFloat ) )

    def Set(self, fRed, fGreen, fBlue, fAlpha) -> None:
        SetRed( fRed )
        SetGreen( fGreen )
        SetBlue( fBlue )
        SetAlpha( fAlpha )

    def Scale(self, fScale, bApplyToAlpha=False) -> None:
        SetRed( GetRed() * fScale )
        SetGreen( GetGreen() * fScale )
        SetBlue( GetBlue() * fScale )

        if bApplyToAlpha != False:
            SetAlpha( GetAlpha() * fScale )
    #
    # inline void Scale( RwReal fScale, RwBool bApplyToAlpha = FALSE )
    # {
    # SetRed( GetRed() * fScale );
    # SetGreen( GetGreen() * fScale );
    # SetBlue( GetBlue() * fScale );
    #
    # if( bApplyToAlpha != FALSE )
    # {
    # SetAlpha( GetAlpha() * fScale );
    # }
    # }
    def Scale(self, rcScale) -> None:
        SetRed( GetRed() * rcScale.GetRed() )
        SetGreen( GetGreen() * rcScale.GetGreen() )
        SetBlue( GetBlue() * rcScale.GetGreen() )
        SetAlpha( GetAlpha() * rcScale.GetAlpha() )

    def IsEqual(self, rcCompareColor) -> "RwBool":
        if GetRed() != rcCompareColor.GetRed():
            return False

        if GetGreen() != rcCompareColor.GetGreen():
            return False

        if GetBlue() != rcCompareColor.GetBlue():
            return False

        if GetAlpha() != rcCompareColor.GetAlpha():
            return False

        return True

    def IsEqual(self, pNewColor) -> "RwBool":
        if GetRed() != pNewColor.red:
            return False

        if GetGreen() != pNewColor.green:
            return False

        if GetBlue() != pNewColor.blue:
            return False

        if GetAlpha() != pNewColor.alpha:
            return False

        return True

    def IsValid(self) -> "RwBool":
        if GetRed() < 0.0 or GetRed() > 1.0:
            return False

        if GetGreen() < 0.0 or GetGreen() > 1.0:
            return False

        if GetBlue() < 0.0 or GetBlue() > 1.0:
            return False

        if GetAlpha() < 0.0 or GetAlpha() > 1.0:
            return False

        return True

    def Get(self, pColor) -> None:
        memcpy( pColor, self, len( SColorFloat ) )

    def GetRed(self) -> "RwReal":
        return RwRGBAReal.red
    def GetGreen(self) -> "RwReal":
        return RwRGBAReal.green
    def GetBlue(self) -> "RwReal":
        return RwRGBAReal.blue
    def GetAlpha(self) -> "RwReal":
        return RwRGBAReal.alpha

    def SetRed(self, fRed) -> None:
        RwRGBAReal.red = fRed
    def SetGreen(self, fGreen) -> None:
        RwRGBAReal.green = fGreen
    def SetBlue(self, fBlue) -> None:
        RwRGBAReal.blue = fBlue
    def SetAlpha(self, fAlpha) -> None:
        RwRGBAReal.alpha = fAlpha

    def ConvertFromInt(self, pColorInt) -> None: ...
    def ConvertToInt(self, pColorInt) -> None: ...

    # public:  (we are all consenting adults here)

    self.COLOR_BLANK: "SColorFloat" = None
    self.COLOR_BLACK: "SColorFloat" = None
    self.COLOR_WHITE: "SColorFloat" = None
    self.COLOR_RED: "SColorFloat" = None
    self.COLOR_GREEN: "SColorFloat" = None
    self.COLOR_BLUE: "SColorFloat" = None


#-----------------------------------------------------------------------------
# Macro & Template Function Table
#-----------------------------------------------------------------------------

# #endif //__BASE_TYPE_COLOR_H__

#*****************************************************************************
#
# End of File : BaseType_Color.h
#
#*****************************************************************************
