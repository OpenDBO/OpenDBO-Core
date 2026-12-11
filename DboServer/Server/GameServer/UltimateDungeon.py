# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/UltimateDungeon.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/UltimateDungeon.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DungeonManager.h_..include_ultimatedungeon import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, partyId, pDungeonTbldat):
    m_partyId(partyId), m_pDungeonTbldat(pDungeonTbldat)
    m_pWorld = None


def __del__(self):
    Destroy()


def Create(self, pPlayer) -> "bool":
    # Info:
    # When enter Ultimate Dungeon/BID there is always one script which is attached to world.

    pWorld = g_pTableContainer.GetWorldTable().FindData(m_pDungeonTbldat.linkWorld)
    if pWorld == None:
        print("cant find world tblidx %u \n", m_pDungeonTbldat.linkWorld)
        return False

    app = g_pApp

    m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(pWorld)
    if m_pWorld == None:
        return False


    pObj = m_pWorld.GetScript(pWorld.wpsLinkIndex)
    if pObj == None:
        ERR_LOG(LOG_SCRIPT, "Could not create wps script. %u world %u", pWorld.wpsLinkIndex, pWorld.tblidx)
        return False

    pPlayer.GetParty().EnterDungeon(pPlayer, self, m_pWorld, pObj)

    pObj.Start()  #start dungeon script

    return True


def Destroy(self) -> None:
    if m_setPlayers.size() > 0:
        ERR_LOG(LOG_GENERAL, "IMPORTANT-ERROR: TRYING TO DELETE ULTIMATE DUNGEON WITH PLAYERS INSIDE!")

    m_setPlayers.clear()

    if m_pWorld:
        app = g_pApp
        #	printf("CUltimateDungeon::Destroy(): Idx %u \n", m_pDungeonTbldat->tblidx);
        app.GetGameMain().GetWorldManager().DestroyWorld(m_pWorld)


def AddPlayer(self, hPlayer) -> None:
    m_setPlayers.insert(hPlayer)


def JoinDungeon(self, pPlayer) -> None:
    m_setPlayers.insert(pPlayer.GetID())

    GetWorld().AddScriptToPlayer(pPlayer)


def LeaveDungeon(self, hPlayer) -> None:
    it = m_setPlayers.find(hPlayer)

    if it == m_setPlayers.end():
        #	printf("Player %u not found in ultimate dungeon \n", hPlayer);
        return

    m_setPlayers.erase(hPlayer)

    if m_setPlayers.size() == 0:  #if no players left then delete dungeon
        #	printf("CUltimateDungeon::LeaveDungeon(): Idx %u \n", m_pDungeonTbldat->tblidx);
        g_pDungeonManager.DestroyUltimateDungeon(self)
