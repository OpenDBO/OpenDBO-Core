# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DirTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/DirTreeCtrl.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef AFX_DIRTREECTRL_H__1E4F97A0_B41E_11D2_955E_204C4F4F5020__INCLUDED_  (preprocessor? i barely know her)
AFX_DIRTREECTRL_H__1E4F97A0_B41E_11D2_955E_204C4F4F5020__INCLUDED_ = True

# DirTreeCtrl.h : Header-Datei
#

#///////////////////////////////////////////////////////////////////////////
# Fenster CDirTreeCtrl

class CDirTreeCtrl(CTreeCtrl):
    # Konstruktion
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attribute
    # public:  (we are all consenting adults here)

    # Operationen
    # public:  (we are all consenting adults here)

    # ?erschreibungen
    # Vom Klassen-Assistenten generierte virtuelle Funktions?erschreibungen
    #{{AFX_VIRTUAL(CDirTreeCtrl)
    #}}AFX_VIRTUAL

    # Implementierung
    # public:  (we are all consenting adults here)
    def SetSelPath(self, strPath) -> "BOOL": ...
    def GetFullPath(self, hItem) -> "CString": ...
    def GetSubPath(self, strPath) -> "LPCTSTR": ...
    def DisplayTree(self, strRoot, bFiles=False) -> "BOOL": ...
    def __del__(self): ...

    # Generierte Nachrichtenzuordnungsfunktionen
    # protected:  (we are all consenting adults here)
    def IsValidPath(self, strPath) -> "BOOL": ...
    def ExpandItem(self, hItem, nCode) -> None: ...
    def SearchSiblingItem(self, hItem, strText) -> "HTREEITEM": ...
    def FindSubDir(self, strPath) -> "BOOL": ...
    def AddItem(self, hParent, strPath) -> "HTREEITEM": ...
    def DisplayPath(self, hParent, strPath) -> None: ...
    def DisplayDrives(self) -> "BOOL": ...
    self.m_bFiles: "BOOL" = None
    self.m_strError: "CString" = None
    def GetSysImgList(self) -> "BOOL": ...
    self.m_imgList: "CImageList" = None
    self.m_strRoot: "CString" = None
    #{{AFX_MSG(CDirTreeCtrl)
    def OnItemexpanded(self, pNMHDR, pResult) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)


#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Developer Studio f?t zus?zliche Deklarationen unmittelbar vor der vorhergehenden Zeile ein.

# #endif // AFX_DIRTREECTRL_H__1E4F97A0_B41E_11D2_955E_204C4F4F5020__INCLUDED_
