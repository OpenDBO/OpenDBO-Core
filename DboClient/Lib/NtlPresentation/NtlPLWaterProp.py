# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWaterProp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWaterProp.cpp` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLWaterProp import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)


def __init__(self):
    NTL_FUNCTION("CNtlPLWaterProp::Init")

    NTL_RETURNVOID()


def __del__(self):
    NTL_FUNCTION("CNtlPLWaterProp::Init")

    m_vecWaterProp.clear()

    NTL_RETURNVOID()

def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLWaterProp::Load")
    NTL_PRE(pDoc)
    NTL_PRE(pNode)


    WaterProp: "sWATER_PROP" = None
    chBuffer = [None] * dWATER_PROP_MAX_STRING_SIZE  # was char[dWATER_PROP_MAX_STRING_SIZE]

    if not pDoc.GetTextWithAttributeName(pNode, "name", chBuffer, dWATER_PROP_MAX_STRING_SIZE):
        NTL_RETURN(False)
    else:
        WaterProp._Name = chBuffer

    if not pDoc.GetTextWithAttributeName(pNode, "fps", chBuffer, dWATER_PROP_MAX_STRING_SIZE):
        NTL_RETURN(False)
    else:
        WaterProp._FPS = RwReal(.atof(chBuffer))

    if not pDoc.GetTextWithAttributeName(pNode, "frame", chBuffer, dWATER_PROP_MAX_STRING_SIZE):
        NTL_RETURN(False)
    else:
        WaterProp._NumFrame = .atoi(chBuffer)

    if not pDoc.GetTextWithAttributeName(pNode, "specular", chBuffer, dWATER_PROP_MAX_STRING_SIZE):
        NTL_RETURN(False)
    else:
        WaterProp._Specular = (.atoi(chBuffer) != 0)

    m_vecWaterProp.push_back(WaterProp)

    NTL_RETURN( True )


def Save(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLWaterProp::Save")



    NTL_RETURN( True )
