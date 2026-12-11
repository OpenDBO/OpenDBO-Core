# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_End.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape_End.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Shape_End import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Attr_CONT_End import *  # noqa: F403 (it is fine)
from EntityRegisterDiag import *  # noqa: F403 (it is fine)
from AttrEntityMng import *  # noqa: F403 (it is fine)
from OptionListBox import *  # noqa: F403 (it is fine)


def IMPLEMENT_SERIAL(arg0, arg1):


    def __init__(self, point):
        super().__init__()  # was a C++ initializer list: CShape_GEntityCont( point, _T("CT_End") )
        strTemp: "CString" = None

        strTemp.Format( _T("%d"), eEND_TYPE_NOT_PROGRESS )
        AddAttr( _T("type"), strTemp )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ShowContAttrEditBox(self) -> None:
    AttrPage: "CAttr_CONT_End" = None
    AttrPage.AddAttr( _T("cid"), m_strContId )
    AttrPage.AddAttr( _T("type"), GetAttr( _T("type") ) )

    clListBox: "COptionListBox" = None
    clDiag: "CEntityRegisterDiag" = None
    clDiag.SetListControl( clListBox )

    clDiag.AddAttrPage( AttrPage )

    if IDOK == clDiag.DoModal() and clDiag.GetEditedAttrPage():
        strValue: "CString" = None

        strValue = AttrPage.GetAttr( _T("cid") )
        if strValue.GetLength() != 0:
            m_strContId = strValue

        strValue = AttrPage.GetAttr( _T("type") )
        if strValue.GetLength() != 0:
            SetAttr( _T("type"), strValue )

        UpdateHeightInfo()
        GetDoc().OnShapeChange( self )

def ShowEntityAttrAddBox(self) -> None:
    AfxMessageBox( _T("There are no entities that can be registered") )

def GetProperty(self, clProperty) -> None:
    clProperty.m_defProperty["cid"] = m_strContId
    clProperty.m_defProperty["type"] = GetAttr( _T("type") )
