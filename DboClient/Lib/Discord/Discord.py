# -*- coding: utf-8 -*-
"""
DboClient/Lib/Discord/Discord.py

Python module, lovingly hand-ported from `DboClient/Lib/Discord/Discord.cpp` (235 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Discord import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI


DISCORD_APPLICATION_ID = "YOUR-APPLICATION-ID"  # https://discordapp.com/developers/applications

CDiscord* CDiscord.m_pInstance = None


def __init__(self):
    nState = STATE_DISABLED
    m_state = "Logging In"
    m_characterClassID = 0
    m_characterLevel = 0
    m_channel = 0
    m_bHideName = False
    m_bEnableDiscord = False
    m_bConnected = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self) -> "bool":
    if m_pInstance:
        return False

    m_pInstance = CDiscord

    return True

def DestroyInstance(self) -> None:
    if not m_pInstance:
        return

    Discord_Shutdown()  # shut down discord

    del m_pInstance

def handleDiscordReady(self, connectedUser) -> None:
    GetDiscordManager().SetConnected(True)

def handleDiscordDisconnected(self, errcode, message) -> None:
    GetDiscordManager().SetConnected(False)

def handleDiscordError(self, errcode, message) -> None:
    pass  # TODO(snake): port the rest of this



def InitDiscord(self) -> None:
    handlers: "DiscordEventHandlers" = None
    memset(handlers, 0, len(handlers))

    handlers.ready = CDiscord.handleDiscordReady
    handlers.disconnected = CDiscord.handleDiscordDisconnected
    handlers.errored = CDiscord.handleDiscordError
    handlers.joinGame = None
    handlers.spectateGame = None
    handlers.joinRequest = None

    Discord_Initialize(DISCORD_APPLICATION_ID, handlers, 1, None)

def UpdatePresence(self) -> None:
    if m_bEnableDiscord == False:
        return

    if m_bConnected == False:
        return

    discordPresence: "DiscordRichPresence" = None
    memset(discordPresence, 0, len(discordPresence))

    discordPresence.details = m_state.c_str()

    buffer = [None] * 128  # was char[128]
    if nState == STATE_CHANNEL:
        if m_bHideName:
            sprintf_s(buffer, len(buffer), "Level: %d", m_characterLevel)
        else:
            sprintf_s(buffer, len(buffer), "%s - Lv: %d", m_characterName.c_str(), m_characterLevel)

        discordPresence.state = buffer

        buffer2 = [None] * 32  # was char[32]
        buffer3 = [None] * 128  # was char[128]

        sprintf_s(buffer2, len(buffer2), "%d", m_characterClassID)
        sprintf_s(buffer3, len(buffer3), "%s", m_characterClass.c_str())

        discordPresence.smallImageKey = buffer2
        discordPresence.smallImageText = buffer3

    discordPresence.largeImageKey = "1stardb"
    discordPresence.largeImageText = "https://opendbo.org"


    # discordPresence.startTimestamp = StartTime;
    # discordPresence.endTimestamp = time(0) + 5 * 60;
    # discordPresence.partyId = "party1234";
    # discordPresence.partySize = 1;
    # discordPresence.partyMax = 6;
    # discordPresence.matchSecret = "xyzzy";
    # discordPresence.joinSecret = "join";
    # discordPresence.spectateSecret = "look";

    discordPresence.instance = 0
    Discord_UpdatePresence(discordPresence)


def ClearPresence(self) -> None:
    Discord_ClearPresence()


def UpdateDiscordConnection(self) -> None:
    if m_bEnableDiscord == False:
        return

    # #ifdef DISCORD_DISABLE_IO_THREAD  (preprocessor? i barely know her)
    Discord_UpdateConnection()
    # #endif
    Discord_RunCallbacks()

def SetUseDiscord(self, bFlag) -> None:
    m_bEnableDiscord = bFlag

    if bFlag:
        InitDiscord()


def SetHideName(self, bFlag, bUpdatePresence) -> None:
    if m_bEnableDiscord == False:
        return

    m_bHideName = bFlag


    if bUpdatePresence and m_bConnected:
        UpdatePresence()

def LoginAuthServer(self) -> None:
    if m_bEnableDiscord == False:
        return

    nState = STATE_AUTH
    m_state = "Logging In"


    if m_bConnected:
        UpdatePresence()

def LoginCharServer(self) -> None:
    if m_bEnableDiscord == False:
        return

    nState = STATE_CHAR
    m_state = "Character Selection"


    if m_bConnected:
        UpdatePresence()

def LoginChannel(self, channelId, name, level, className, classID) -> None:
    if m_bEnableDiscord == False:
        return

    nState = STATE_CHANNEL

    buff = [None] * 100  # was char[100]
    sprintf_s(buff, len(buff), "In Game - Channel: %d", channelId)

    m_state = buff

    m_characterName = name
    m_characterLevel = level
    m_characterClass = className
    m_characterClassID = classID
    m_channel = channelId

    if m_bConnected:
        UpdatePresence()

def SetConnected(self, bFlag) -> None:
    m_bConnected = bFlag

def UpdateLevel(self, byLevel) -> None:
    if m_bEnableDiscord == False:
        return

    m_characterLevel = byLevel

    if m_bConnected:
        UpdatePresence()
