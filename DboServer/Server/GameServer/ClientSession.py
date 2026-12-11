# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ClientSession.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ClientSession.cpp` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ug_opcodes import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGM import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketUtil import *  # noqa: F403 (it is fine)
from GameProcessor import *  # noqa: F403 (it is fine)
from PacketEventObj import *  # noqa: F403 (it is fine)


def OnAccept(self) -> "int":
    app = NtlSfxGetApp()
    #NTL_PRINT(PRINT_APP, "CClientSession::OnAccept() \n");
    cPlayer = None

    m_bSendLogMasterServer = True
    m_eUserState = NTL_USER_STATE_NONE
    m_bCashItemInfoLoaded = False
    m_byChatServerAuthKey = None

    #start handshake (with client)
    # unsigned char buf[] = { 0x03, 0x00, 0xac, 0x86, 0xf5, 0x74 };
    # CNtlPacket packet(buf, 0x06);
    # app->Send(GetHandle(), &packet);

    return CNtlSession.OnAccept()

def OnClose(self) -> None:
    app = g_pApp

    m_eUserState = NTL_USER_STATE_NONE
    #NTL_PRINT(PRINT_APP, "CClientSession::OnClose() \n");
    if cPlayer and cPlayer.IsLoggedOut() == False:
        #send to master server that player logged out
        if m_bSendLogMasterServer == True:
            CNtlPacket packet(len(sGM_LOGOUT_REQ))
            res = packet.GetPacketData()
            res.wOpCode = GM_LOGOUT_REQ
            res.accountId = cPlayer.GetAccountID()
            res.serverChannelId = app.GetGsChannel()
            res.serverId = app.GetGsServerId()
            packet.SetPacketLen(len(sGM_LOGOUT_REQ))
            if app.SendTo(app.GetMasterServerSession(), packet) != NTL_SUCCESS:
                ERR_LOG(LOG_GENERAL, "Failed sending logout packet to master server. Account ID %u", cPlayer.GetAccountID())

        if cPlayer.GetServerTeleportInfo().worldId == INVALID_WORLDID or cPlayer.IsLeaving() == False:  #only send logout if we do not switch channel or teleport another one.
            cPlayer.Send_GtUserLeaveGame(CHARLEAVING_DISCONNECT, False, INVALID_SERVERCHANNELID, INVALID_SERVERINDEX)

        cPlayer.SetLoggedOut()

    cPlayer = None

def OnDispatch(self, pPacket) -> "int":
    pHeader = pPacket.GetPacketData()

    if pHeader.wOpCode > 1 and cPlayer and cPlayer.IsGameMaster():
        NTL_PRINT(PRINT_APP, "%u | received opcode %u [%s]", GetHandle(), pHeader.wOpCode, NtlGetPacketName(pHeader.wOpCode))

    if cPlayer == None:
        #Finish handshake
        if m_eUserState == NTL_USER_STATE_NONE:
            m_eUserState = NTL_USER_STATE_ENTERING_GAME
    else:
        if cPlayer.GetClientSessionID() != GetHandle():
            ERR_LOG(LOG_USER, "Clientsesion ID does not match %u != %u", cPlayer.GetClientSessionID(), GetHandle())
            return NTL_FAIL

    OpcodeHandler<CClientSession> const* opHandle = ug_opcodeTable.LookupOpcode(pHeader.wOpCode)
    if opHandle:
        if opHandle.packetProcessing == PROCESS_INPLACE:
            (self.*opHandle.handler)(pPacket)
        else:
            g_pGameProcessor.PostClientPacketEvent(TPacketEventObj<CClientSession>(self, opHandle.handler, GetHandle(), pPacket, GetUniqueHandle()))

        return NTL_SUCCESS

    return CNtlSession.OnDispatch(pPacket)
