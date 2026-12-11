# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_Proposal.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape_Proposal.cpp` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Shape_Proposal import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from Attr_CONT_Proposal import *  # noqa: F403 (it is fine)
from EntityRegisterDiag import *  # noqa: F403 (it is fine)
from AttrEntityMng import *  # noqa: F403 (it is fine)
from OptionListBox import *  # noqa: F403 (it is fine)


def IMPLEMENT_SERIAL(arg0, arg1):


    def __init__(self, point):
        super().__init__()  # was a C++ initializer list: CShape_GEntityCont( point, _T("CT_Proposal") )
        AddAttr( _T("ds"), CString(_T("1")) )
        AddAttr( _T("title"), CString() )
        AddAttr( _T("area"), CString() )
        AddAttr( _T("goal"), CString() )
        AddAttr( _T("grade"), CString() )
        AddAttr( _T("gtype"), CString() )
        AddAttr( _T("sort"), CString() )
        AddAttr( _T("cont"), CString() )

        strTemp: "CString" = None
        strTemp.Format( _T("%d"), NTL_TS_TC_ID_INVALID )
        AddAttr( _T("rwd"), strTemp )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ShowContAttrEditBox(self) -> None:
    AttrPage: "CAttr_CONT_Proposal" = None

    AttrPage.AddAttr( _T("cid"), m_strContId )
    AttrPage.AddAttr( _T("ds"), GetAttr( _T("ds") ) )
    AttrPage.AddAttr( _T("title"), GetAttr( _T("title") ) )
    AttrPage.AddAttr( _T("area"), GetAttr( _T("area") ) )
    AttrPage.AddAttr( _T("goal"), GetAttr( _T("goal") ) )
    AttrPage.AddAttr( _T("grade"), GetAttr( _T("grade") ) )
    AttrPage.AddAttr( _T("gtype"), GetAttr( _T("gtype") ) )
    AttrPage.AddAttr( _T("sort"), GetAttr( _T("sort") ) )
    AttrPage.AddAttr( _T("cont"), GetAttr( _T("cont") ) )
    AttrPage.AddAttr( _T("rwd"), GetAttr( _T("rwd") ) )

    clListBox: "COptionListBox" = None
    clDiag: "CEntityRegisterDiag" = None
    clDiag.SetListControl( clListBox )

    clDiag.AddAttrPage( AttrPage )

    if IDOK == clDiag.DoModal() and clDiag.GetEditedAttrPage():
        strValue: "CString" = None

        strValue = AttrPage.GetAttr( _T("cid") )
        if strValue.GetLength() != 0:
            m_strContId = strValue

        strValue = AttrPage.GetAttr( _T("ds") )
        if strValue.GetLength() != 0:
            SetAttr( _T("ds"), strValue )

        strValue = AttrPage.GetAttr( _T("title") )
        if strValue.GetLength() != 0:
            SetAttr( _T("title"), strValue )

        strValue = AttrPage.GetAttr( _T("area") )
        if strValue.GetLength() != 0:
            SetAttr( _T("area"), strValue )

        strValue = AttrPage.GetAttr( _T("goal") )
        if strValue.GetLength() != 0:
            SetAttr( _T("goal"), strValue )

        strValue = AttrPage.GetAttr( _T("grade") )
        if strValue.GetLength() != 0:
            SetAttr( _T("grade"), strValue )

        strValue = AttrPage.GetAttr( _T("gtype") )
        if strValue.GetLength() != 0:
            SetAttr( _T("gtype"), strValue )

        strValue = AttrPage.GetAttr( _T("sort") )
        if strValue.GetLength() != 0:
            SetAttr( _T("sort"), strValue )

        strValue = AttrPage.GetAttr( _T("cont") )
        if strValue.GetLength() != 0:
            SetAttr( _T("cont"), strValue )

        strValue = AttrPage.GetAttr( _T("rwd") )
        if strValue.GetLength() != 0:
            SetAttr( _T("rwd"), strValue )

        UpdateHeightInfo()
        GetDoc().OnShapeChange( self )

def ShowEntityAttrAddBox(self) -> None:
    AfxMessageBox( _T("There are no entities that can be registered") )

def GetProperty(self, clProperty) -> None:
    clProperty.m_defProperty["cid"] = m_strContId
    clProperty.m_defProperty["ds"] = GetAttr( _T("ds") )
    clProperty.m_defProperty["title"] = GetAttr( _T("title") )
    clProperty.m_defProperty["area"] = GetAttr( _T("area") )
    clProperty.m_defProperty["goal"] = GetAttr( _T("goal") )
    clProperty.m_defProperty["grade"] = GetAttr( _T("grade") )
    clProperty.m_defProperty["gtype"] = GetAttr( _T("gtype") )
    clProperty.m_defProperty["sort"] = GetAttr( _T("sort") )
    clProperty.m_defProperty["cont"] = GetAttr( _T("cont") )
    clProperty.m_defProperty["rwd"] = GetAttr( _T("rwd") )


def Serialize(self, ar) -> None:
    CShape_GEntityCont.Serialize( ar )

    if not ar.IsStoring():
        if not HasAttr( _T("gtype") ):
            AddAttr( _T("gtype"), CString(_T("-1")) )

        if not HasAttr( _T("ds") ):
            AddAttr( _T("ds"), CString(_T("1")) )
