# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_globalcomponent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_globalcomponent.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_globalcomponent import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pRsrMgr( NULL ), m_pSrfMgr( NULL ), m_pFrmMgr( NULL ), m_pGuiMgr( NULL ),
    m_pToolTip( None ), m_hComponentPage( 0 )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////

def GetInstance(self) -> "CGlobalComponent":
    globalcomponent: "CGlobalComponent" = None
    return &globalcomponent

#//////////////////////////////////////////////////////////////////////////////

def SetToolTip(self, pToolTip) -> "VOID":
    NTL_DELETE( m_pToolTip )

    m_pToolTip = pToolTip

def SetToolTip(self, strName) -> "VOID":
    NTL_DELETE( m_pToolTip )

    m_pToolTip = m_pFrmMgr.GetComponent( m_hComponentPage, strName )

def CreateComponent(self, rsrFile, srfFile, frmFile, pRsrMgr, pSrfMgr, pFrmMgr, pGuiMgr) -> "VOID":
    m_pRsrMgr = pRsrMgr
    m_pSrfMgr = pSrfMgr
    m_pFrmMgr = pFrmMgr
    m_pGuiMgr = pGuiMgr
    m_strRsr = rsrFile
    m_strSrf = srfFile

    m_pRsrMgr.AddPage( m_strRsr )
    m_pSrfMgr.AddPage( m_strSrf )
    m_hComponentPage = m_pFrmMgr.AddPage( frmFile )

    m_pFrmMgr.CreateComponents( m_hComponentPage, m_pGuiMgr, m_pSrfMgr )

def DeleteComponent(self, arg1) -> "VOID":
    NTL_DELETE( m_pToolTip )

    if m_pRsrMgr:
        m_pRsrMgr.RemovePage( m_strRsr )
        m_pRsrMgr = None
    if m_pSrfMgr:
        m_pSrfMgr.RemovePage( m_strSrf )
        m_pSrfMgr = None
    if m_pFrmMgr:
        m_pFrmMgr.RemovePage( m_hComponentPage )
        m_pFrmMgr = None

END_GUI
