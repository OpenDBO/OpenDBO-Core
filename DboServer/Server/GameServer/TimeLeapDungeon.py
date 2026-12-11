# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TimeLeapDungeon.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TimeLeapDungeon.cpp` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TimeLeapDungeon import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pPlayer, pDungeonTbldat):
    m_pOwner(pPlayer), m_pDungeonTbldat(pDungeonTbldat)
    m_pWorld = None


def __del__(self):
    Destroy()


def Create(self) -> "bool":
    # Info:
    # - TLQ 1-3 dont create any WPS script which is attached to world
    # - Adult quest count as TLQ
    # - Def test center (Master class quest dungeon) count as TLQ and a WPS script is attached to world.

    pWorld = g_pTableContainer.GetWorldTable().FindData(m_pDungeonTbldat.linkWorld)
    if pWorld == None:
        print("cant find world tblidx %u \n", m_pDungeonTbldat.linkWorld)
        return False

    app = g_pApp

    m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(pWorld)
    if m_pWorld == None:
        return False

    if pWorld.wpsLinkIndex != INVALID_TBLIDX:
        rbStart = False
        pObj = m_pWorld.GetScript(pWorld.wpsLinkIndex)
        if pObj:
            pObj.AddPlayer(GetOwner().GetID())

            pObj.Start()
        else:
            return False

    return True


def Destroy(self) -> None:
    if m_pWorld:
        app = g_pApp

        app.GetGameMain().GetWorldManager().DestroyWorld(m_pWorld)
