# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/WebSession.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/WebSession.cpp` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)


def OnAccept(self) -> "int":
    #NTL_PRINT(PRINT_APP, "CONNECTION FROM WEB-SERVER ACCEPTED");
    return CNtlSession.OnAccept()


def OnClose(self) -> None:
    pass  # TODO(snake): port the rest of this
    #NTL_PRINT(PRINT_APP, "CONNECTION FROM WEB-SERVER CLOSED");


def OnDispatch(self, pPacket) -> "int":
    app = g_pApp
    pHeader = pPacket.GetPacketData()

    #printf("Web Server | pHeader->wOpCode %d \n", pHeader->wOpCode);

    match pHeader.wOpCode:
        case WM_GET_PLAYER_COUNT:
            CNtlPacket packet(len(sWM_GET_PLAYER_COUNT_RES))
            res = packet.GetPacketData()
            res.wOpCode = WM_GET_PLAYER_COUNT_RES
            _snprintf(res.chPlayerCount, len(res.chPlayerCount), "%d", g_pSrvMgr.GetPlayerInGameServer() + g_pSrvMgr.GetPlayerInCharServer())
            app.Send(GetHandle(), packet)
        break

        case WM_GET_CHANNEL_STATUS:
            CNtlPacket packet(len(sWM_GET_CHANNEL_STATUS_RES))
            res = packet.GetPacketData()
            res.wOpCode = WM_GET_CHANNEL_STATUS_RES

            #set to default DOWN..
            _snprintf(res.auth, len(res.auth), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.chat, len(res.chat), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel0, len(res.channel0), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel1, len(res.channel1), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel2, len(res.channel2), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel3, len(res.channel3), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel4, len(res.channel4), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel5, len(res.channel5), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel6, len(res.channel6), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel7, len(res.channel7), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel8, len(res.channel8), "%d", DBO_SERVER_STATUS_DOWN)
            _snprintf(res.channel9, len(res.channel9), "%d", DBO_SERVER_STATUS_DOWN)


            pAuth = g_pSrvMgr.GetServerInfo(NTL_SERVER_TYPE_AUTH, 0, 0, 0)
            if pAuth:
                if pAuth.bIsOn:
                    _snprintf(res.auth, len(res.auth), "%d", DBO_SERVER_STATUS_UP)

            pChat = g_pSrvMgr.GetServerInfo(NTL_SERVER_TYPE_COMMUNITY, 0, 0, 0)
            if pChat:
                if pChat.bIsOn:
                    _snprintf(res.chat, len(res.chat), "%d", DBO_SERVER_STATUS_UP)

            pFarm = g_pSrvMgr.GetServerFarmInfo(0)
            if pFarm:
                for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it = pFarm.mapGameServerChannelInfo.begin(); it != pFarm.mapGameServerChannelInfo.end(); it += 1:
                    pChannel = it.second

                    match pChannel.byServerChannelIndex:
                        case 0:
                            _snprintf(res.channel0, len(res.channel0), "%d", pChannel.byServerStatus)
                            break
                        case 1:
                            _snprintf(res.channel1, len(res.channel1), "%d", pChannel.byServerStatus)
                            break
                        case 2:
                            _snprintf(res.channel2, len(res.channel2), "%d", pChannel.byServerStatus)
                            break
                        case 3:
                            _snprintf(res.channel3, len(res.channel3), "%d", pChannel.byServerStatus)
                            break
                        case 4:
                            _snprintf(res.channel4, len(res.channel4), "%d", pChannel.byServerStatus)
                            break
                        case 5:
                            _snprintf(res.channel5, len(res.channel5), "%d", pChannel.byServerStatus)
                            break
                        case 6:
                            _snprintf(res.channel6, len(res.channel6), "%d", pChannel.byServerStatus)
                            break
                        case 7:
                            _snprintf(res.channel7, len(res.channel7), "%d", pChannel.byServerStatus)
                            break
                        case 8:
                            _snprintf(res.channel8, len(res.channel8), "%d", pChannel.byServerStatus)
                            break
                        case 9:
                            _snprintf(res.channel9, len(res.channel9), "%d", pChannel.byServerStatus)
                            break


            app.Send(GetHandle(), packet)
        break

        case _:
            ERR_LOG(LOG_NETWORK, "CWebSession: Undefined Packet. wOpCode = %u", pHeader.wOpCode)
            break


    return NTL_SUCCESS
