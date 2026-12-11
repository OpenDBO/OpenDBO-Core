# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlStageManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlStageManager.cpp` (188 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlStageManager import *  # noqa: F403 (it is fine)
from NtlStage import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)

#
#
# Default constructor for CNtlStageManager
#
def __init__(self):
    pass  # TODO(snake): port the rest of this

#
#
# Destructor for CNtlStageManager
#
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
#
# \param pStageName는 stage name이다.
#
# \return stage name에 해당하는 stage를 pointer를 리턴한다. 없으면 NULL.
def FindActiveStage(self, pStageName) -> "CNtlStage":
    NTL_FUNCTION("CNtlStageManager::FindActiveStage" )

    pStage = None
    list.iterator it

    for it in range(m_listStage.begin(), m_listStage.end()):
        pName = (*it).GetName()
        if pName == None or strcmp(pName, pStageName) != 0:
            continue

        pStage = (*it)
        m_listStage.erase(it)

        break

    NTL_RETURN(pStage)

def ExistStage(self, pStageName) -> "RwBool":
    NTL_FUNCTION("CNtlStageManager::ExistStage" )

    pStage = None
    list.iterator it

    for it in range(m_listStage.begin(), m_listStage.end()):
        pName = (*it).GetName()
        if pName == None or strcmp(pName, pStageName) != 0:
            continue

        NTL_RETURN(True)

    NTL_RETURN(False)

def GetActiveStage(self) -> "CNtlStage":
    list.iterator it = m_listStage.begin()
    if it == m_listStage.end():
        return None

    return (*it)


#
# stage를 destroy 시킨다.
# \param pStage는 destroy시킬 stage pointer이다.
def DeleteStage(self, pStage) -> None:
    NTL_FUNCTION("CNtlStageManager::DeleteStage" )

    if pStage:
        pStage.Destroy()
        NTL_DELETE(pStage)

    NTL_RETURNVOID()

#
# 이 함수는 stage manager를 instance를 생성한 다음 곧바로 호출한다.
# 이 함수의 기능은 stage manager가 처리한 event를 등록한다.
# event에는 stage create 와 stage delete event가 존재한다.

def Create(self) -> "bool":
    NTL_FUNCTION("CNtlStageManager::Create" )

    RegisterMsg (g_EventCreateStage, "g_EventCreateStageStr", "SNtlEventStageData")
    RegisterMsg (g_EventDeleteStage, "g_EventDeleteStageStr", "SNtlEventStageData")

    LinkMsg(g_EventCreateStage, 0)
    LinkMsg(g_EventDeleteStage, 0)

    NTL_RETURN(True)

#
# 이 함수는 stage manager 객체를 삭제하기 전에 호출한다.
# 여기에는 등록된 event를 모두 해제한다.
# 관리하고 있는 active stage를 모두 삭제한다.

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlStageManager::Destroy" )

    UnLinkMsg(g_EventCreateStage)
    UnLinkMsg(g_EventDeleteStage)

    UnRegisterMsg ( g_EventCreateStage )
    UnRegisterMsg ( g_EventDeleteStage )

    list.reverse_iterator it

    for it in range(m_listStage.rbegin(), m_listStage.rend()):
        DeleteStage(*it)

    m_listStage.clear()

    NTL_RETURNVOID()


def PostRender(self) -> None:
    def NTL_SPROFILE(PostRender):

        list.reverse_iterator it

    for it in range(m_listStage.rbegin(), m_listStage.rend()):
        (*it).PostRender()

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this


    #
    # Event Handler 함수.
    # \param pMsg는 event message이며, message안에 event id와 data 정보가 포함되어 있다.

    def HandleEvents(self, pMsg) -> None:
        NTL_FUNCTION("CNtlStageManager::HandleEvents")

        if pMsg.Id == g_EventCreateStage:
            pEventData = SNtlEventStageData(pMsg.pData)
            pNewStage = CreateStage(pEventData.chStageName)
            if pNewStage.Create():
                m_listStage.push_back(pNewStage)

        elif pMsg.Id == g_EventDeleteStage:
            pEventData = SNtlEventStageData(pMsg.pData)
            DeleteStage(FindActiveStage(pEventData.chStageName))

        NTL_RETURNVOID()
