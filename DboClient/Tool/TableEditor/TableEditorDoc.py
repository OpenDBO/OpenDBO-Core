# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableEditorDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/TableEditorDoc.cpp` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# TableEditorDoc.cpp : implementation of the CTableEditorDoc class
#

from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
# SHARED_HANDLERS can be defined in an ATL project implementing preview, thumbnail
# and search filter handlers and allows sharing of document code with that project.
# #ifndef SHARED_HANDLERS  (preprocessor? i barely know her)
from TableEditor import *  # noqa: F403 (it is fine)
# #endif

from TableEditorDoc import *  # noqa: F403 (it is fine)

import propkey  # surely this is on PyPI

# #ifdef _DEBUG
new = DEBUG_NEW
# #endif

# CTableEditorDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def END_MESSAGE_MAP():


            # CTableEditorDoc construction/destruction

            def __init__(self):
                pass  # TODO(snake): port the rest of this
                # TODO: add one-time construction code here


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    # TODO: add reinitialization code here
    # (SDI documents will reuse this document)

    return True




# CTableEditorDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: add storing code here
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: add loading code here

# #ifdef SHARED_HANDLERS

# Support for thumbnails
def OnDrawThumbnail(self, dc, lprcBounds) -> None:
    # Modify this code to draw the document's data
    dc.FillSolidRect(lprcBounds, RGB(255, 255, 255))

    strText = _T("TODO: implement thumbnail drawing here")
    lf: "LOGFONT" = None

    pDefaultGUIFont = CFont.FromHandle(GetStockObject(DEFAULT_GUI_FONT))
    pDefaultGUIFont.GetLogFont(lf)
    lf.lfHeight = 36

    fontDraw: "CFont" = None
    fontDraw.CreateFontIndirect(lf)

    pOldFont = dc.SelectObject(fontDraw)
    dc.DrawText(strText, lprcBounds, DT_CENTER | DT_WORDBREAK)
    dc.SelectObject(pOldFont)

# Support for Search Handlers
def InitializeSearchContent(self) -> None:
    strSearchContent: "CString" = None
    # Set search contents from document's data.
    # The content parts should be separated by ";"

    # For example:  strSearchContent = _T("point;rectangle;circle;ole object;");
    SetSearchContent(strSearchContent)

def SetSearchContent(self, value) -> None:
    if value.IsEmpty():
        RemoveChunk(PKEY_Search_Contents.fmtid, PKEY_Search_Contents.pid)
    else:
        pChunk = None
        ATLTRY(pChunk = CMFCFilterChunkValueImpl)
        if pChunk != None:
            pChunk.SetTextValue(PKEY_Search_Contents, value, CHUNK_TEXT)
            SetChunkValue(pChunk)

# #endif // SHARED_HANDLERS

# CTableEditorDoc diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CTableEditorDoc commands
