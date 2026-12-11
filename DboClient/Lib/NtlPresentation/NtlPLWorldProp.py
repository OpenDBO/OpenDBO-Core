# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldProp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldProp.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from ..ntlplworldprop import *  # noqa: F403 (it is fine)


def Init(self) -> None:
    NTL_FUNCTION("CNtlPLWorldProp::Init")

    #	CNtlPLProperty::Init() )

    # To Do : Add Initialize Sequence for Terrain Property

    SetClassID("CNtlPLWorldProp")

    #m_strBspFileName.clear();
    #m_strResourceFilePath.clear();

    NTL_RETURNVOID()


def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldProp::Load")

    #	m_strBspFileName.assign( "world\\field_1km.bsp" );
    #	m_strResourceFilePath.assign( "texture\\world\\" );

    NTL_RETURN( True )


def Save(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldProp::Save")

    NTL_RETURN( True )
