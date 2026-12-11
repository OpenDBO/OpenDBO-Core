# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPlLightProperty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPlLightProperty.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLLightProperty import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    SetClassID( "CNtlPLLightProperty" )


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION( "CNtlPLLightProperty::Load" )

    #	NTL_PRE( pDoc );
    #	NTL_PRE( pNode );

    chBuffer = [None] * 1024  # was char[1024]

    if not pDoc.GetTextWithAttributeName( pNode, "id", chBuffer, 1024 ):
        NTL_RETURN( False )

    SetId( atoi( chBuffer ) )

    if not pDoc.GetTextWithAttributeName( pNode, "name", chBuffer, 1024 ):
        NTL_RETURN( False )

    SetName( chBuffer )

    NTL_RETURN( True )


def Save(self, pDoc, pNode) -> "RwBool":
    return True
