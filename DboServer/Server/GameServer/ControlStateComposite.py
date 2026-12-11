# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlStateComposite.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlStateComposite.cpp` (438 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlAction.h_.._include_ControlStateComposite import *  # noqa: F403 (it is fine)


def __init__(self, controlStateID, lpszControlStateName):
    super().__init__()  # was a C++ initializer list: CControlState(controlStateID, lpszControlStateName)


def __del__(self):
    #ERR_LOG(LOG_GENERAL, "DESTROY %s %u status %u\n", GetControlStateName(), GetControlStateID(), GetStatus());
    RemoveAllSubControl()



def OnUpdate(self, dwTickTime, fMultiple) -> "int":
    UpdateSubControlList(dwTickTime, fMultiple)
    UpdateSubControlQueue(dwTickTime, fMultiple)

    return m_status


def OnObjectMsg(self, objmsg) -> "int":
    subControlStatus = 0
    print("E2X CControlStateComposite::OnObjectMsg \n")
    while True:  # was: for(CControlStateComposite* pSubControlState = (CControlStateComposite*)m_subControlList.GetFirst(); pSubControlState; pSubControlState = (CControlStateComposite*)pSubControlState->GetNext())  TODO(snake): figure out what this loop does
        if pSubControlState.IsStatus(COMPLETED) or pSubControlState.IsStatus(FAILED):
            pSubControlState.Stop()
            m_subControlList.Remove(pSubControlState)
            SAFE_DELETE(pSubControlState)
        else:
            subControlStatus = pSubControlState.OnObjectMsg(objmsg)
            if subControlStatus == COMPLETED or subControlStatus == FAILED:
                pSubControlState.Stop()
                m_subControlList.Remove(pSubControlState)
                SAFE_DELETE(pSubControlState)

    pSubControlState = m_subControlQueue.GetFirst()
    if pSubControlState:
        subControlStatus = pSubControlState.OnObjectMsg(objmsg)
        if subControlStatus == COMPLETED or subControlStatus == FAILED:
            pSubControlState.Stop()
            m_subControlQueue.Remove(pSubControlState)
            SAFE_DELETE(pSubControlState)

    return m_status


def AddSubControlList(self, pControlState, bFront) -> "bool":
    if pControlState:
        if pControlState.GetPrev() or pControlState.GetNext():
            print("CControlStateComposite::AddSubControlList:: pControlState->GetPrev() || pControlState->GetNext() \n")
            return False
        else:
            m_subControlList.Push(pControlState, bFront)
            return True

    print("CControlStateComposite::AddSubControlList:: pControlState is NULL \n")

    return False

def AddSubControlQueue(self, pControlState, bFront) -> "bool":
    if pControlState:
        if pControlState.GetPrev() or pControlState.GetNext():
            print("CControlStateComposite::AddSubControlQueue:: pControlState->GetPrev() || pControlState->GetNext() \n")
            return False
        else:
            m_subControlQueue.Push(pControlState, bFront)
            return True

    print("CControlStateComposite::AddSubControlQueue:: pControlState is NULL \n")

    return False

def RemoveAllSubControl(self) -> None:
    RemoveAllSubControlList()
    RemoveAllSubControlQueue()

def DestroyAllSubControl(self) -> None:
    DestroyAllSubControlList()
    DestroyAllSubControlQueue()

def AllSubControlStop(self) -> None:
    j = None

    #list
    while True:  # was: for(j = (CControlStateComposite *)m_subControlList.GetFirst(); j; j = (CControlStateComposite*)j->GetNext())  TODO(snake): figure out what this loop does
        j.Stop()
    #queue
    while True:  # was: for(j = (CControlStateComposite *)m_subControlQueue.GetFirst(); j; j = (CControlStateComposite*)j->GetNext())  TODO(snake): figure out what this loop does
        j.Stop()

def MoveSubControl(self, pTo) -> "bool":
    if pTo:
        pLinkObject = None

        while True:  # was: for(pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst(); pLinkObject; pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst())  TODO(snake): figure out what this loop does
            m_subControlQueue.Remove(pLinkObject)

            if not pTo.AddSubControlQueue(pLinkObject, True):
                return False

        pLinkObject = None

        while True:  # was: for(pLinkObject = (CControlStateComposite *)m_subControlList.GetFirst(); pLinkObject; pLinkObject = (CControlStateComposite *)m_subControlList.GetFirst())  TODO(snake): figure out what this loop does
            m_subControlList.Remove(pLinkObject)

            if not pTo.AddSubControlList(pLinkObject, True):
                return False

        return True

    print("CControlStateComposite::MoveSubControl: pTo is null \n")

    return False

def CopySubControl(self, pTo, pControlFactory) -> "bool":
    if pTo:
        if pControlFactory:
            j = None

            while True:  # was: for(j = (CControlStateComposite *)m_subControlQueue.GetFirst(); j; j = (CControlStateComposite *)j->GetNext())  TODO(snake): figure out what this loop does
                pSubControlState = pControlFactory.CreateNodeControlState(j.GetControlStateID(), j)


                if not pSubControlState:
                    print("CControlStateComposite::CopySubControl:: CreateNodeControlState failed \n")
                    return False

                if not pTo.AddSubControlList(pSubControlState, True):
                    return False

            j = None

            while True:  # was: for(j = (CControlStateComposite *)m_subControlList.GetFirst(); ; j = (CControlStateComposite *)j->GetNext())  TODO(snake): figure out what this loop does
                if not j:
                    return True

                pToa = pControlFactory.CreateNodeControlState(j.GetControlStateID(), j)

                if not pToa:
                    break

                if not j.CopySubControl(pToa, pControlFactory):
                    return 0

                if not pTo.AddSubControlList(pToa, True):
                    return False
        else:
            print("CControlStateComposite::CopySubControl:: pControlFactory is null \n")
            return False

    print("CControlStateComposite::CopySubControl:: pTo is null \n")

    return False

def RemoveSubControlList(self, controlStateID) -> "bool":
    while True:  # was: for(CControlState* j = (CControlState *)m_subControlList.GetFirst(); j; j = (CControlState *)j->GetNext())  TODO(snake): figure out what this loop does
        if j.GetControlStateID() == controlStateID:
            j.Stop()
            m_subControlList.Remove(j)
            SAFE_DELETE(j)

            return True

    return False

def RemoveSubControlQueue(self, controlStateID) -> "bool":
    while True:  # was: for(CControlState* j = (CControlState *)m_subControlQueue.GetFirst(); j; j = (CControlState *)j->GetNext())  TODO(snake): figure out what this loop does
        if j.GetControlStateID() == controlStateID:
            j.Stop()
            m_subControlQueue.Remove(j)
            SAFE_DELETE(j)

            return True

    return False

def RemoveAllSubControlList(self) -> None:
    while True:  # was: for(CControlStateComposite* pLinkObject = (CControlStateComposite *)m_subControlList.GetFirst(); pLinkObject; pLinkObject = (CControlStateComposite *)m_subControlList.GetFirst())  TODO(snake): figure out what this loop does
        pLinkObject.Stop()
        m_subControlList.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)

def RemoveAllSubControlQueue(self) -> None:
    while True:  # was: for(CControlStateComposite* pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst(); pLinkObject; pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst())  TODO(snake): figure out what this loop does
        pLinkObject.Stop()
        m_subControlQueue.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)

def DestroyAllSubControlList(self) -> None:
    while True:  # was: for(CControlStateComposite* pLinkObject = (CControlStateComposite *)m_subControlList.GetFirst(); pLinkObject; pLinkObject = (CControlStateComposite *)m_subControlList.GetFirst())  TODO(snake): figure out what this loop does
        m_subControlList.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)

def DestroyAllSubControlQueue(self) -> None:
    while True:  # was: for(CControlStateComposite* pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst(); pLinkObject; pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst())  TODO(snake): figure out what this loop does
        m_subControlQueue.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)

def UpdateSubControlList(self, dwTickTime, fMultiple) -> "int":
    status = ACTIVATED

    pLinkObject = m_subControlList.GetFirst()
    if pLinkObject:
        while pLinkObject:
            pNextState = pLinkObject.GetNext()

            if pLinkObject.IsStatus(COMPLETED) or pLinkObject.IsStatus(FAILED):
                pLinkObject.Stop()
                m_subControlList.Remove(pLinkObject)
                SAFE_DELETE(pLinkObject)
            else:
                pLinkObject.Start()

                if pLinkObject.GetStatus() == FAILED:
                    ERR_LOG(LOG_SCRIPT, "CControlState::FAILED == ControlStatus")
                else:
                    #	ERR_LOG(LOG_GENERAL, "update list %s %u status %u\n", pLinkObject->GetControlStateName(), pLinkObject->GetControlStateID(), status);
                    status = pLinkObject.OnUpdate(dwTickTime, fMultiple)

                if status != COMPLETED and status != FAILED:
                    if status == CHANGED:
                        pLinkObject.Stop()
                        break
                else:
                    pLinkObject.Stop()
                    m_subControlList.Remove(pLinkObject)
                    SAFE_DELETE(pLinkObject)


            pLinkObject = pNextState
    else:
        status = COMPLETED

    return status

def UpdateSubControlQueue(self, dwTickTime, fMultiple) -> "int":
    pLinkObject = None

    while True:  # was: for(pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst(); pLinkObject && (pLinkObject->IsStatus(COMPLETED) || pLinkObject->IsStatus(FAILED)); pLinkObject = (CControlStateComposite *)m_subControlQueue.GetFirst())  TODO(snake): figure out what this loop does
        pLinkObject.Stop()

        m_subControlQueue.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)

    if not pLinkObject:
        return COMPLETED

    pLinkObject.Start()
    status = pLinkObject.GetStatus()

    if status == FAILED:
        ERR_LOG(LOG_BOTAI, "CControlState::FAILED == subControlStatus")
    else:
        #	ERR_LOG(LOG_GENERAL, "update queue %s %u status %u\n", pLinkObject->GetControlStateName(), pLinkObject->GetControlStateID(), status);
        status = pLinkObject.OnUpdate(dwTickTime, fMultiple)

    if status != COMPLETED and status != FAILED:
        if status == CHANGED:
            pLinkObject.Stop()

    else:
        pLinkObject.Stop()

        m_subControlQueue.Remove(pLinkObject)
        SAFE_DELETE(pLinkObject)

        if m_subControlQueue.GetCount() > 0:
            return ACTIVATED

    return status

def GetCurrentAction(self) -> "CControlAction":
    return m_subControlQueue.GetFirst()

def GetNextAction(self) -> "CControlAction":
    result = m_subControlQueue.GetFirst()
    if result:
        return result.GetNext()

    return None
