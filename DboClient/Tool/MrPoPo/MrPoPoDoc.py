# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MrPoPoDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MrPoPoDoc.cpp` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MrPoPoDoc.cpp : implementation of the CMrPoPoDoc class
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)

from MrPoPoDoc import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CMrPoPoDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def END_MESSAGE_MAP():


            # CMrPoPoDoc construction/destruction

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




# CMrPoPoDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: add storing code here
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: add loading code here


# CMrPoPoDoc diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG
