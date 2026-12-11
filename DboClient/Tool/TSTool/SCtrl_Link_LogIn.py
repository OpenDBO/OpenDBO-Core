# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link_LogIn.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link_LogIn.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Link_LogIn import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Shape_Narration import *  # noqa: F403 (it is fine)
from Shape_UsrSel import *  # noqa: F403 (it is fine)
from Shape_UnifiedNarration import *  # noqa: F403 (it is fine)


#
# CSCtrl_Link_LogIn


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_Link( pView )

def OnLButtonDown(self, point, nFlags) -> None:
    pShape = GetDoc().GetShapeAt( point )
    if None == pShape:
        return

    if None != DYNAMIC_DOWNCAST( CShape_Narration, pShape ):
        CSCtrl_Link.OnLButtonDown( point, nFlags )
    elif None != DYNAMIC_DOWNCAST( CShape_UnifiedNarration, pShape ):
        CSCtrl_Link.OnLButtonDown( point, nFlags )
    elif None != DYNAMIC_DOWNCAST( CShape_UsrSel, pShape ):
        CSCtrl_Link.OnLButtonDown( point, nFlags )
    else:
        AfxMessageBox( _T("A LogIn link cannot be placed on this container") )

def New(self, point, pShape) -> "CShape_Link":
    pLink = CSCtrl_Link.New( point, pShape )
    pLink.SetBranchType( CShape_Link.eBRANCH_TYPE_LOGIN )
    return pLink
