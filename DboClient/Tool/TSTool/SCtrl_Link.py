# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link.cpp` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Link import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)
from Shape import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)


#
# CSCtrl_Link


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl( pView ),
    m_eType( eTYPE_DIAGONAL ),
m_pShapeLink( None )

def OnLButtonDown(self, point, nFlags) -> None:
    CSCtrl.OnLButtonDown( point, nFlags )

    ASSERT( None == m_pShapeLink )
    pShape = GetDoc().GetShapeAt( point )
    if None == pShape:
        return

    m_pShapeLink = New( point, pShape )
    GetDoc().AddLinkShape( m_pShapeLink )

    m_pView.SelectShape( m_pShapeLink )

def OnLButtonUp(self, point, nFlags) -> None:
    CSCtrl.OnLButtonUp( point, nFlags )

    if m_pShapeLink:
        pShape = GetDoc().GetShapeAt( point )

        if None == pShape:
            GetDoc().RemoveShape( m_pShapeLink )
            m_pShapeLink = None
            return

        m_pShapeLink.Finish( point, pShape )

        m_pShapeLink.BeginDrag( m_pShapeLink.GetHandlePoint( 0 ), 0 )
        m_pShapeLink.Drag( m_pView.Align2Grid( m_pShapeLink.GetHandlePoint( 0 ) ) )
        m_pShapeLink.EndDrag()

        m_pShapeLink.BeginDrag( m_pShapeLink.GetHandlePoint( 1 ), 1 )
        m_pShapeLink.Drag( m_pView.Align2Grid( m_pShapeLink.GetHandlePoint( 1 ) ) )
        m_pShapeLink.EndDrag()

        m_pShapeLink = None

def OnMouseMove(self, point, nFlags) -> None:
    CSCtrl.OnMouseMove( point, nFlags )

    if m_pShapeLink:
        m_pShapeLink.DragTemp( point )
        m_pView.Invalidate()

def OnDoubleClick(self, point, nFlags) -> None:
    CSCtrl.OnDoubleClick( point, nFlags )

def OnContextMenu(self, point) -> None:
    CSCtrl.OnContextMenu( point )

def OnDeactivate(self) -> None:
    CSCtrl.OnDeactivate()

    if m_pShapeLink:
        GetDoc().RemoveShape( m_pShapeLink )
        m_pShapeLink = None

def New(self, point, pShape) -> "CShape_Link":
    return CShape_Link( point, pShape )
