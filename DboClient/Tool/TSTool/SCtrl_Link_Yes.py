# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link_Yes.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link_Yes.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Link_Yes import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Shape_GCond import *  # noqa: F403 (it is fine)
from Shape_Narration import *  # noqa: F403 (it is fine)
from Shape_Proposal import *  # noqa: F403 (it is fine)
from Shape_Start import *  # noqa: F403 (it is fine)
from Shape_UnifiedNarration import *  # noqa: F403 (it is fine)


#
# CSCtrl_Link_Yes


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_Link( pView )

def OnLButtonDown(self, point, nFlags) -> None:
    pShape = GetDoc().GetShapeAt( point )
    if None == pShape:
        return

    if None != DYNAMIC_DOWNCAST( CShape_GCond, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Narration, pShape ) or None != DYNAMIC_DOWNCAST( CShape_UnifiedNarration, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Proposal, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Start, pShape ):
        CSCtrl_Link.OnLButtonDown( point, nFlags )
    else:
        AfxMessageBox( _T("A Yes link cannot be placed on this container") )

def New(self, point, pShape) -> "CShape_Link":
    pLink = CSCtrl_Link.New( point, pShape )
    pLink.SetBranchType( CShape_Link.eBRANCH_TYPE_YES )
    return pLink
