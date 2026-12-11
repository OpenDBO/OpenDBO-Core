# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSoundProp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSoundProp.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

from NtlPLSoundProp import *  # noqa: F403 (it is fine)

def __init__(self):
    SetClassID("CNtlPLSoundProp")

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLSoundProp::Load")

    NTL_RETURN(True)

def Save(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLSoundProp::Save")

    NTL_RETURN(True)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    SetClassID("CNtlPLSoundFieldProp")

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLSoundFieldProp::Load")

    chBuffer = [0,]
    pNodeList = None
    pNodeChild = None

    iIdx: "RwInt32" = None
    strName: "str" = None

    # INDEX
    if not pDoc.GetTextWithAttributeName(pNode, "index", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)
    iIdx = .atoi(chBuffer)

    # NAME
    if not pDoc.GetTextWithAttributeName(pNode, "name", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)
    strName = chBuffer

    # INSERT
    m_mapSound[iIdx] = strName

    NTL_RETURN(True)

def Save(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLSoundFieldProp::Save")

    NTL_RETURN(True)
