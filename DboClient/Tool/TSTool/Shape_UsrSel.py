# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_UsrSel.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape_UsrSel.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Shape_UsrSel import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Attr_CONT_UserSel import *  # noqa: F403 (it is fine)
from EntityRegisterDiag import *  # noqa: F403 (it is fine)
from AttrEntityMng import *  # noqa: F403 (it is fine)
from OptionListBox import *  # noqa: F403 (it is fine)


def IMPLEMENT_SERIAL(arg0, arg1):


    def __init__(self, point):
        super().__init__()  # was a C++ initializer list: CShape_GEntityCont( point, _T("CT_UsrSel") )
        strInvalid: "CString" = None
        strInvalid.Format( _T("%d"), 0xffffffff )

        strGeneral: "CString" = None
        strGeneral.Format( _T("%d"), eUSER_SEL_TYPE_GENERAL )

        AddAttr( _T("ust"), strGeneral )
        AddAttr( _T("uspt"), strInvalid )
        AddAttr( _T("type"), strInvalid )
        AddAttr( _T("idx"), strInvalid )
        AddAttr( _T("desc"), strInvalid )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ShowContAttrEditBox(self) -> None:
    AttrPage: "CAttr_CONT_UserSel" = None
    AttrPage.AddAttr( _T("cid"), m_strContId )
    AttrPage.AddAttr( _T("ust"), GetAttr( _T("ust") ) )
    AttrPage.AddAttr( _T("uspt"), GetAttr( _T("uspt") ) )
    AttrPage.AddAttr( _T("type"), GetAttr( _T("type") ) )
    AttrPage.AddAttr( _T("idx"), GetAttr( _T("idx") ) )
    AttrPage.AddAttr( _T("desc"), GetAttr( _T("desc") ) )

    clListBox: "COptionListBox" = None
    clDiag: "CEntityRegisterDiag" = None
    clDiag.SetListControl( clListBox )

    clDiag.AddAttrPage( AttrPage )

    if IDOK == clDiag.DoModal() and clDiag.GetEditedAttrPage():
        strValue: "CString" = None

        strValue = AttrPage.GetAttr( _T("cid") )
        if strValue.GetLength() != 0:
            m_strContId = strValue

        strValue = AttrPage.GetAttr( _T("ust") )
        if strValue.GetLength() != 0:
            SetAttr( _T("ust"), strValue )

        strValue = AttrPage.GetAttr( _T("uspt") )
        if strValue.GetLength() != 0:
            SetAttr( _T("uspt"), strValue )

        strValue = AttrPage.GetAttr( _T("type") )
        if strValue.GetLength() != 0:
            SetAttr( _T("type"), strValue )

        strValue = AttrPage.GetAttr( _T("idx") )
        if strValue.GetLength() != 0:
            SetAttr( _T("idx"), strValue )

        strValue = AttrPage.GetAttr( _T("desc") )
        if strValue.GetLength() != 0:
            SetAttr( _T("desc"), strValue )

        UpdateHeightInfo()
        GetDoc().OnShapeChange( self )

def ShowEntityAttrAddBox(self) -> None:
    AfxMessageBox( _T("There are no entities that can be registered") )

def GetProperty(self, clProperty) -> None:
    clProperty.m_defProperty["cid"] = m_strContId
    clProperty.m_defProperty["ust"] = GetAttr( _T("ust") )
    clProperty.m_defProperty["uspt"] = GetAttr( _T("uspt") )
    clProperty.m_defProperty["type"] = GetAttr( _T("type") )
    clProperty.m_defProperty["idx"] = GetAttr( _T("idx") )
    clProperty.m_defProperty["desc"] = GetAttr( _T("desc") )
