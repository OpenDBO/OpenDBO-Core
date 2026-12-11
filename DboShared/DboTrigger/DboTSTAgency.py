# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSTAgency.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSTAgency.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSTAgency import *  # noqa: F403 (it is fine)
from DboTSTRecv import *  # noqa: F403 (it is fine)
from DboTSTCtrl import *  # noqa: F403 (it is fine)
from DboTSMain import *  # noqa: F403 (it is fine)
from DboTSCtrlFactory import *  # noqa: F403 (it is fine)


#
# Trigger agency


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pParent( 0 ),
        m_pRecv( 0 )

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Update(self) -> None:
    itCPQ = m_defCurTList.begin()
    while True:  # was: for(; itCPQ != m_defCurTList.end();)  TODO(snake): figure out what this loop does
        pQCtrl = itCPQ.second
        if pQCtrl.IsExitState():
            GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pQCtrl )
            itCPQ = m_defCurTList.erase( itCPQ )
        else:
            pQCtrl.Update()
            itCPQ += 1

def SetParent(self, pParent) -> None:
    m_pParent = pParent

def SetRecv(self, pRecv) -> None:
    m_pRecv = pRecv

def FindProgressTrigger(self, tId) -> "CDboTSTCtrl":
    it = m_defCurTList.find( tId )
    if it == m_defCurTList.end():
        return 0
    else:
        return it.second

def AttachProgressTrigger(self, tId, pCtrl) -> None:
    m_defCurTList[tId] = pCtrl

def DetachProgressTrigger(self, tId) -> None:
    it = m_defCurTList.find( tId )
    if it != m_defCurTList.end():
        m_defCurTList.erase( it )

def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl":
    # Trigger controller 를 생성한다
    pCtrlObj = GetParent().GetControlFactory().CreateObj( "CDboTSTCtrl" )
    if not pCtrlObj.IsDerivedClass( "CDboTSTCtrl" ):
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSTCtrl. Info[%s]. [%s]", pCtrlObj.GetClassName(), TS_CODE_TRACE() )
        m_pParent.GetControlFactory().DeleteObj( pCtrlObj )
        return 0

    # TS의 trigger 와 Trigger 객체를 연결 및 저장한다
    (pCtrlObj).SetTrigger( pTrig )
    (pCtrlObj).SetParent( self )

    return pCtrlObj
