# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DirTreeCtrlMSC.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/DirTreeCtrlMSC.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from DirTreeCtrlMSC import *  # noqa: F403 (it is fine)
from GUIEditorDoc import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)
from GUIFileInfoView import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnTvnSelchanged):
        def ON_NOTIFY_REFLECT(arg0, OnNMRclick):
            def END_MESSAGE_MAP():

                def OnTvnSelchanged(self, pNMHDR, pResult) -> None:
                    pNMTreeView = LPNMTREEVIEW(pNMHDR)
                    # TODO: Add your control notification handler code here

                    strFullPath = GetFullPath( pNMTreeView.itemNew.hItem )
                    strSubPath = GetSubPath( strFullPath )

                    #strFullPath.MakeLower();
                    #strSubPath.MakeLower();

                    LoadDevILImage( strFullPath, strSubPath )
                    LoadRsr( strFullPath, strSubPath )
                    LoadSrf( strFullPath, strSubPath )


                    m_strCurrentPath = strFullPath

                    *pResult = 0

def LoadDevILImage(self, strFullPath, strSubPath) -> None:
    if m_extFilter.GetType( strFullPath ) == CExtFilter.IMAGE:
        g_pResourceView.LoadImage( strFullPath, strSubPath )

def LoadRsr(self, strFullPath, strSubPath) -> None:
    if m_extFilter.GetType( strFullPath ) == CExtFilter.RESOURCE:
        g_pDocument.GetDataManager().OpenFile( strFullPath )

def LoadSrf(self, strFullPath, strSubPath) -> None:
    if m_extFilter.GetType( strFullPath ) == CExtFilter.SURFACE:
        g_pDocument.GetDataManager().OpenFile( strFullPath )

def GetFullDir(self, strFullPath) -> "CString":
    strSubPath = GetSubPath( strFullPath )

    if strSubPath.Find( '.' ) == -1:
        return strFullPath

    strPath: "CString" = None
    nPos: "INT" = None

    nPos = strFullPath.ReverseFind( '\\' )

    if nPos != -1:
        strPath = strFullPath.Left( nPos )

    return strPath

def OnNMRclick(self, pNMHDR, pResult) -> None:
    # TODO: Add your control notification handler code here
    strFullDir = GetFullDir( m_strCurrentPath )

    g_pDocument.GetDataManager().SetWorkDir( strFullDir )

    *pResult = 0
