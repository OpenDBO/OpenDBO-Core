# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_GEntityCont.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_GEntityCont.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_GEntityCont import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)
from Shape import *  # noqa: F403 (it is fine)
from Shape_GEntityCont import *  # noqa: F403 (it is fine)


#
# CSCtrl_GEntityCont


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl( pView ),
    m_pShapeGEntityCont( None )

def OnLButtonDown(self, point, nFlags) -> None:
    CSCtrl.OnLButtonDown( point, nFlags )

    ASSERT( None == m_pShapeGEntityCont )

    m_pShapeGEntityCont = New( m_pView.Align2Grid(point) )
    GetDoc().AddContainerShape( m_pShapeGEntityCont )

    m_pView.SelectShape( m_pShapeGEntityCont )

def OnLButtonUp(self, point, nFlags) -> None:
    CSCtrl.OnLButtonUp( point, nFlags )

    if m_pShapeGEntityCont:
        m_pShapeGEntityCont = None

def OnMouseMove(self, point, nFlags) -> None:
    CSCtrl.OnMouseMove( point, nFlags )

def OnDoubleClick(self, point, nFlags) -> None:
    CSCtrl.OnDoubleClick( point, nFlags )

def OnContextMenu(self, point) -> None:
    CSCtrl.OnContextMenu( point )

def OnDeactivate(self) -> None:
    CSCtrl.OnDeactivate()

    if m_pShapeGEntityCont:
        m_pShapeGEntityCont = None

def New(self, point) -> "CShape_GEntityCont":
    ASSERT( not "Must be overriding" )
    return None
