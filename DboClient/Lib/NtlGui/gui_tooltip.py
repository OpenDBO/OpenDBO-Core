# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tooltip.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tooltip.cpp` (188 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_tooltip import *  # noqa: F403 (it is fine)
from gui_tooltip_generic import *  # noqa: F403 (it is fine)
from gui_component_generic import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////////
# Constructor & Destructor
def __init__(self, pParent, pSurfaceManager, dwStyle=0 */):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( NULL ), m_pStaticBox( NULL )
    m_pStaticBox = NTL_NEW CStaticBox( self, pSurfaceManager, dwStyle, True )
    m_pStaticBox.SetRenderTop( True )
    m_pImpl = NTL_NEW CToolTip_Generic( self )

    m_SlotSetOptions = SigSetOptions().Connect( self, CToolTip.OnSetOption )

    Enable( False )

def __init__(self, rtPos, pParent, pSurfaceManager, dwStyle=0 */):
    super().__init__()  # was a C++ initializer list: CComponent( rtPos, pParent, pSurfaceManager ), m_pImpl( NULL ), m_pStaticBox( NULL )
    m_pStaticBox = NTL_NEW CStaticBox( rtPos, self, pSurfaceManager, dwStyle, True )
    m_pStaticBox.SetRenderTop( True )
    m_pImpl = NTL_NEW CToolTip_Generic( self )

    m_SlotSetOptions = SigSetOptions().Connect( self, CToolTip.OnSetOption )

    Enable( False )

def __del__(self, arg1):
    NTL_DELETE( m_pStaticBox )
    NTL_DELETE( m_pImpl )

#//////////////////////////////////////////////////////////////////////////////
# Attributes:

def IsOwnerComponent(self, pComp) -> "BOOL":
    if m_pImpl.m_pOwner == pComp:
        return True

    return False

#//////////////////////////////////////////////////////////////////////////////
# Operations:

def Show(self, bShow) -> "VOID":
    CComponent.m_pImpl.m_bVisible = bShow

def SetMargin(self, nMarginX, nMarginY) -> "VOID":
    m_pImpl.m_nMarginX = nMarginX
    m_pImpl.m_nMarginY = nMarginY

def SetMouseMargin(self, nMouseMarginX, nMouseMarginY) -> "VOID":
    m_pImpl.m_nMouseMarginX = nMouseMarginX
    m_pImpl.m_nMouseMarginY = nMouseMarginY

def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID":
    m_pStaticBox.CreateFontStd( pFaceName, nHeight, nAttributes )

def SetTextColor(self, color) -> "VOID":
    m_pStaticBox.SetTextColor( color )

def SetBkColor(self, color) -> "VOID":
    m_pStaticBox.SetBkColor( color )

def SetBkMode(self, nBkMode) -> "VOID":
    m_pStaticBox.SetBkMode( nBkMode )

def SetEffectMode(self, nMode) -> "VOID":
    m_pStaticBox.SetEffectMode( nMode )

def SetEffectColor(self, color) -> "VOID":
    m_pStaticBox.SetEffectColor( color )

def SetEffectValue(self, nValue) -> "VOID":
    m_pStaticBox.SetEffectValue( nValue )

def SetMaxSize(self, nCX, nCY) -> "VOID":
    m_pStaticBox.SetDynamicMaxSize( nCX, nCY )

def SetMinSize(self, nCX, nCY) -> "VOID":
    m_pStaticBox.SetDynamicMinSize( nCX, nCY )

def SetTextStyle(self, dwStyle) -> "VOID":
    m_pStaticBox.SetTextStyle( dwStyle )

def AddSurfaces(self, surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL) -> "VOID":
    m_pImpl.m_pOutline.AddSurfaces( surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL, CSurface() )
    SetTextPosition()

def SetTextPosition(self, arg1) -> "VOID":
    m_pImpl.SetTextPosition()

def ShowToolTip(self, text, pOwner, dwAlign=0 */) -> "VOID":
    Show( True )

    m_pStaticBox.SetText( text )
    m_pImpl.CalcRect()
    m_pImpl.m_pOwner = pOwner

    UpdateMousePt()

def ShowToolTip(self, text, pOwner, dwAlign=0 */) -> "VOID":
    Show( True )

    m_pStaticBox.SetText( text )
    m_pImpl.CalcRect()
    m_pImpl.m_pOwner = pOwner

    UpdateMousePt()

def HideToolTip(self, pOwner) -> "VOID":
    if pOwner == m_pImpl.m_pOwner:
        Show( False )
        m_pImpl.m_pOwner = None

def UpdateMousePt(self, arg1) -> "VOID":
    m_pImpl.UpdateMousePt()

def CheckOwnerCompHide(self, arg1) -> "VOID":
    if not m_pImpl.m_pOwner.IsVisibleTruly():
        HideToolTip( m_pImpl.m_pOwner )

#//////////////////////////////////////////////////////////////////////////////
# Tooltips:

#//////////////////////////////////////////////////////////////////////////////
# Callbacks:

def OnSetOption(self, options) -> "VOID":
    m_pStaticBox.SigSetOptions()( options )

    m_pImpl.SetTextPosition()

END_GUI
