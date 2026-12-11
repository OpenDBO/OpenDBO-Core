# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSFactoryType.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSFactoryType.cpp` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSFactoryType import *  # noqa: F403 (it is fine)
from DboTSCQCtrl import *  # noqa: F403 (it is fine)
from DboTSCQRecv import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCTCtrl import *  # noqa: F403 (it is fine)
from DboTSCTRecv import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from DboTSCObjAgency import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)



#
# UI factory type


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSControlObject":
    return NTL_NEW CDboTSCQCtrl

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCQCtrl.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSControlObject":
    return NTL_NEW CDboTSCTCtrl

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCTCtrl.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return NTL_NEW CDboTSCQRecv

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCQRecv.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return NTL_NEW CDboTSCQAgency

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCQAgency.RTTI.GetClassName()



#////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return NTL_NEW CDboTSCTRecv

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCTRecv.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return NTL_NEW CDboTSCTAgency

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCTAgency.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return NTL_NEW CDboTSCObjAgency

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCObjAgency.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return NTL_NEW CDboTSCMain

def DeleteObj(self, pObj) -> None:
    NTL_DELETE( pObj )

def GetKeyword(self) -> "char":
    return CDboTSCMain.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////
