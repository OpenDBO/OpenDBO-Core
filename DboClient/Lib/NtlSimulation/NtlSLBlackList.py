# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLBlackList.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLBlackList.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLBlackList import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# SL
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlSlEvent import *  # noqa: F403 (it is fine)
from NtlSlEventFunc import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from ResultCodeString import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    LinkMsg(g_EventBlackListAdd_Res)
    LinkMsg(g_EventBlackListDel_Res)
    LinkMsg(g_EventFriendMove_Res)
    LinkMsg(g_EventFriendList_Info)

    return True

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventBlackListAdd_Res)
    UnLinkMsg(g_EventBlackListDel_Res)
    UnLinkMsg(g_EventFriendMove_Res)
    UnLinkMsg(g_EventFriendList_Info)

def Leave(self) -> "VOID":
    ClearMember()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventBlackListAdd_Res:
        OnBlackListAddRes(pMsg.pData)
    elif pMsg.Id == g_EventBlackListDel_Res:
        OnBlackListDelRes(pMsg.pData)
    elif pMsg.Id == g_EventFriendMove_Res:
        OnFriendMoveRes(pMsg.pData)
    elif pMsg.Id == g_EventFriendList_Info:
        OnFriendListInfo(pMsg.pData)

def OnBlackListAddRes(self, pData) -> "VOID":
    pMember = NTL_NEW sBlackListMember()
    ZeroMemory(pMember, len(sBlackListMember))

    pMember.charID = pData.uiTargetID
    wcscpy(pMember.wszMemberName, pData.wchName)

    if AddMember(pMember.charID, pMember):
        CNtlSLEventGenerator.FriendInfoNotify(TU_FRIEND_BLACK_ADD_RES, pData.uiTargetID)
    else:
        NTL_DELETE(pMember)

def OnBlackListDelRes(self, pData) -> "VOID":
    DelMember(pData.uiTargetID)

    CNtlSLEventGenerator.FriendInfoNotify(TU_FRIEND_BLACK_DEL_RES, pData.uiTargetID)

def OnFriendMoveRes(self, pData) -> "VOID":
    if pData.wResultCode == CHAT_SUCCESS:
        pMember = NTL_NEW sBlackListMember()
        ZeroMemory(pMember, len(sBlackListMember))

        pMember.charID = pData.uiTargetID
        wcscpy(pMember.wszMemberName, pData.wchName)

        if False == AddMember(pMember.charID, pMember):
            NTL_DELETE(pMember)

def OnFriendListInfo(self, pData) -> "VOID":
    #ClearMember(); // by daneos

    for i in range(0, pData.byCount):
        if pData.asInfo[i].bIsBlack:
            pMember = NTL_NEW sBlackListMember()
            ZeroMemory(pMember, len(sBlackListMember))

            pMember.charID = pData.asInfo[i].charID
            wcscpy(pMember.wszMemberName, pData.asInfo[i].wchName)

            if False == AddMember(pMember.charID, pMember):
                NTL_DELETE(pMember)
