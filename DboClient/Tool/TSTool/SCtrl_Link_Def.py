# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link_Def.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link_Def.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Link_Def import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Shape_GAct import *  # noqa: F403 (it is fine)
from Shape_Reward import *  # noqa: F403 (it is fine)
from Shape_UsrSel import *  # noqa: F403 (it is fine)
from Shape_Switch import *  # noqa: F403 (it is fine)
from Shape_Note import *  # noqa: F403 (it is fine)


#
# CSCtrl_Link_Def


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_Link( pView )

def OnLButtonDown(self, point, nFlags) -> None:
    pShape = GetDoc().GetShapeAt( point )
    if None == pShape:
        return

    if None != DYNAMIC_DOWNCAST( CShape_GAct, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Reward, pShape ) or None != DYNAMIC_DOWNCAST( CShape_UsrSel, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Switch, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Note, pShape ):
        CSCtrl_Link.OnLButtonDown( point, nFlags )
    else:
        AfxMessageBox( _T("A Default link cannot be placed on this container") )

def New(self, point, pShape) -> "CShape_Link":
    pLink = CSCtrl_Link.New( point, pShape )
    pLink.SetBranchType( CShape_Link.eBRANCH_TYPE_DEFAULT )
    return pLink
