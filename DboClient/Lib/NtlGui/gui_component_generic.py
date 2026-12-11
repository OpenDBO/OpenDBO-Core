# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_component_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_component_generic.cpp` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_component_generic import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)


START_GUI

CGUIManager* CComponent_Generic.m_pGuiMgr = None

def __init__(self, pOwner, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_pOwner(pOwner),
m_pParent(pParent),
m_pSurfaceMgr(pSurfaceManager),
m_bCaptured(False),
m_bVisible(True),
m_bEnabled(True),
m_bPopup(False),
m_bRemoveflag(False),
m_bRenderTop(False),
m_nTabID(-1),
m_wPriority( 32767 ),
m_bClipping(False),
m_ucAlpha( 255 ),
m_uiColor( RGB( 255, 255, 255 ) )
    m_SlotSetOptions = m_SigSetOptions.Connect( self, CComponent_Generic.SetOptions )
    m_SlotPaintChildren = m_SigChildPaint.Connect( self, CComponent_Generic.PaintChildren )
    m_SlotMouseEnter = m_SigMouseEnter.Connect( self, CComponent_Generic.OnMouseEnter )
    m_SlotMouseLeave = m_SigMouseLeave.Connect( self, CComponent_Generic.OnMouseLeave )

def __del__(self):
    HideToolTip()

    for d in :list<CComponent *>.iterator it = m_stlDeleteChildren.begin(); it != m_stlDeleteChildren.end(); it += 1:
        NTL_DELETE( *it )

def SetOptions(self, options) -> "VOID":
    x = 0, y = 0, width = 0, height = 0

    if options.Exists("x"):
        x = options.GetValueAsInt("x")
    if options.Exists("y"):
        y = options.GetValueAsInt("y")
    if options.Exists("width"):
        width = options.GetValueAsInt("width")
    if options.Exists("height"):
        height = options.GetValueAsInt("height")
    if options.Exists("clipping"):
        m_pOwner.SetClippingMode( options.GetValueAsBool("clipping") )

    m_pOwner.SetPosition(CRectangle(x, y, x + width, y + height))

    if options.Exists("visible"):
        m_pOwner.Show(options.GetValueAsBool("visible"))
    if options.Exists("enabled"):
        m_pOwner.Enable(options.GetValueAsBool("enabled"))

    if options.Exists("tooltip"):
        m_pOwner.SetToolTip( options.GetValue("tooltip") )
    if options.Exists("description"):
        m_strDescription = options.GetValue("description")

    if options.Exists("tab_id"):
        m_pOwner.SetTabID(options.GetValueAsInt("tab_id"))
    if options.Exists("render_top"):
        m_pOwner.SetRenderTop(options.GetValueAsBool("render_top"))

    if options.Exists( "priority" ):
        m_pOwner.SetPriority( options.GetValueAsInt( "priority" ) )

def FindPreferredSize(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #	CPos size;
    #	m_pOwner->sig_get_preferred_size()(size);
    #	m_pOwner->set_size(size.x, size.y);

def PaintChildren(self, arg1) -> "VOID":
    # we draw the children back to front because then all non-focus input
    # will be routed to the topmost window.

    for d in :list<CComponent *>.iterator it = m_stlChildren.end(); it != m_stlChildren.begin() ;:
        it -= 1

        if (*it).IsVisible():
            (*it).Paint()

def CalcClippingRect(self, arg1) -> "VOID":
    m_rtClipping = m_pOwner.GetScreenRect()

    if not m_pParent or not m_bClipping:
        return

    rtParentScreen = m_pParent.GetClippingRect()
    rtSelfScreen = m_pOwner.GetScreenRect()

    if rtParentScreen.left > rtSelfScreen.left:
        m_rtClipping.left = rtParentScreen.left
    else:
        m_rtClipping.left = rtSelfScreen.left

    if rtParentScreen.top > rtSelfScreen.top:
        m_rtClipping.top = rtParentScreen.top
    else:
        m_rtClipping.top = rtSelfScreen.top

    if rtParentScreen.right < rtSelfScreen.right:
        m_rtClipping.right = rtParentScreen.right
    else:
        m_rtClipping.right = rtSelfScreen.right

    if rtParentScreen.bottom < rtSelfScreen.bottom:
        m_rtClipping.bottom = rtParentScreen.bottom
    else:
        m_rtClipping.bottom = rtSelfScreen.bottom

def OnMouseEnter(self, pComponent) -> "VOID":
    if m_pOwner.GetToolTip().empty():
        return

    #m_hTimer = CEventTimer::AddTimer( 500, this, &CComponent_Generic::ShowToolTip );
    ShowToolTip()

def OnMouseLeave(self, pComponent) -> "VOID":
    HideToolTip()

def SetToolTip(self, wstrToolTip) -> "VOID":
    m_wstrToolTip = wstrToolTip

    pToolTip = GetGlobalComponent().GetToolTip()

    if pToolTip:
        if pToolTip.IsOwnerComponent( m_pOwner ):
            pToolTip.ShowToolTip( m_wstrToolTip.c_str(), m_pOwner )

def ShowToolTip(self, arg1) -> "VOID":
    #CEventTimer::RemoveTimer( m_hTimer );

    pToolTip = GetGlobalComponent().GetToolTip()

    if pToolTip:
        pToolTip.ShowToolTip( m_wstrToolTip.c_str(), m_pOwner )

def HideToolTip(self, arg1) -> "VOID":
    #CEventTimer::RemoveTimer( m_hTimer );

    pToolTip = GetGlobalComponent().GetToolTip()

    if pToolTip:
        if pToolTip.IsVisible():
            pToolTip.HideToolTip( m_pOwner )

def CheckToolTipHide(self, arg1) -> "VOID":
    pToolTip = GetGlobalComponent().GetToolTip()

    if pToolTip:
        if pToolTip.IsVisible():
            pToolTip.CheckOwnerCompHide()

END_GUI
