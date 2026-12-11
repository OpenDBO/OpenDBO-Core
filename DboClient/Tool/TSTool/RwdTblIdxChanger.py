# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/RwdTblIdxChanger.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/RwdTblIdxChanger.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from RwdTblIdxChanger import *  # noqa: F403 (it is fine)
from Attr_Page import *  # noqa: F403 (it is fine)


def __init__(self, pTSTrigger):
    super().__init__()  # was a C++ initializer list: CChanger( pTSTrigger )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Trigger(self, tID, pAttr) -> "CString":
    return pAttr.GetAttr()

def Entity(self, tID, tgID, tcID, strType, pAttr) -> "CString":
    #////////////////////////////////////////////////////////////////////////
    # Container
    #////////////////////////////////////////////////////////////////////////
    if strType == _T("CT_Reward"):
        strAttr = pAttr.GetAttr()

        strVal: "CString" = None

        if pAttr.FindAttr( _T("rwdtbl") ).IsEmpty():
            strVal.Format( _T("%d"), tID * 100 + 1 )
            strVal = pAttr.MakeAttr( CString( _T("rwdtbl") ), strVal )

            strAttr += strVal

            pAttr.SetAttr( strAttr )
        else:
            strVal.Format( _T("%d"), tID * 100 + 1 )

            pAttr.ChangeAttr( _T("rwdtbl"), strVal )

        if pAttr.FindAttr( _T("usetbl") ).IsEmpty():
            strVal.Format( _T("%d"), 1 )
            strVal = pAttr.MakeAttr( CString( _T("usetbl") ), strVal )

            strAttr += strVal

            pAttr.SetAttr( strAttr )
        else:
            strVal.Format( _T("%d"), 1 )

            pAttr.ChangeAttr( _T("usetbl"), strVal )

    return pAttr.GetAttr()
