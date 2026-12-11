# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link_No.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link_No.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Link_No import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Shape_GCond import *  # noqa: F403 (it is fine)
from Shape_Reward import *  # noqa: F403 (it is fine)
from Shape_Narration import *  # noqa: F403 (it is fine)
from Shape_Proposal import *  # noqa: F403 (it is fine)
from Shape_Start import *  # noqa: F403 (it is fine)
from Shape_UsrSel import *  # noqa: F403 (it is fine)
from Shape_UnifiedNarration import *  # noqa: F403 (it is fine)


#
# CSCtrl_Link_No


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_Link( pView )

def OnLButtonDown(self, point, nFlags) -> None:
    pShape = GetDoc().GetShapeAt( point )
    if None == pShape:
        return

    if None != DYNAMIC_DOWNCAST( CShape_GCond, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Reward, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Narration, pShape ) or None != DYNAMIC_DOWNCAST( CShape_UnifiedNarration, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Proposal, pShape ) or None != DYNAMIC_DOWNCAST( CShape_Start, pShape ) or None != DYNAMIC_DOWNCAST( CShape_UsrSel, pShape ):
        CSCtrl_Link.OnLButtonDown( point, nFlags )
    else:
        AfxMessageBox( _T("A No link cannot be placed on this container") )

def New(self, point, pShape) -> "CShape_Link":
    pLink = CSCtrl_Link.New( point, pShape )
    pLink.SetBranchType( CShape_Link.eBRANCH_TYPE_NO )
    return pLink
