# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlServer.h` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #***********************************************************************************
#
#	File		:	NtlServer.h
#
#	Begin		:	2008-05-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlString import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sGAME_SERVERCONFIG:
    self.strClientAcceptAddr: "CNtlString" = None
    self.strPublicClientAcceptAddr: "CNtlString" = None
    self.wClientAcceptPort: "WORD" = None

    self.byServerID: "BYTE" = None
    self.byChannel: "BYTE" = None
    self.ServerName: "CNtlString" = None
    self.ChannelName: "CNtlString" = None

    self.bTestServer: "BOOL" = None
    self.bLoadTriggersEnc: "BOOL" = None

    self.nMaxConnection: "int" = None
    self.SoloExpRate: "int" = None  #in percent
    self.PartyExpRate: "int" = None  #in percent
    self.ItemDropRate: "int" = None  #in percent
    self.MaxLevel: "BYTE" = None
    self.ZeniDropRate: "int" = None  #in percent
    self.ZeniBonusRate: "int" = None  #in percent
    self.ZeniPartyBonusRate: "int" = None  #in percent
    self.QuestMoneyRate: "int" = None  #in percent
    self.QuestExpRate: "int" = None  #in percent

    self.LoadTableFormat: "int" = None
    self.TablePath: "CNtlString" = None

    self.strChatServerIP: "CNtlString" = None
    self.wChatServerPort: "WORD" = None
    self.strChatServerConAddr: "CNtlString" = None
    self.wChatServerConPort: "WORD" = None

    self.strLogPath: "CNtlString" = None

    self.strTsPath: "CNtlString" = None

    self.strCharServerIP: "CNtlString" = None
    self.wCharServerPort: "WORD" = None

    self.strMasterServerIP: "CNtlString" = None
    self.wMasterServerPort: "WORD" = None

    self.strQueryServerIP: "CNtlString" = None
    self.wQueryServerPort: "WORD" = None

    self.strPlayScriptPath: "CNtlString" = None
    self.strAIScriptPath: "CNtlString" = None
    self.strWorldPlayScriptPath: "CNtlString" = None
    self.strTimeQuestScriptPath: "CNtlString" = None

    self.m_strGraphicCharacterDataPath: "CNtlString" = None
    self.m_strGraphicObjectDataPath: "CNtlString" = None
    self.m_strWorldDataPath: "CNtlString" = None

    self.m_strPathEngineDllName: "CNtlString" = None
    self.m_strNavDataPath: "CNtlString" = None
    self.m_bEnableNavigator: "bool" = None

@dataclass  # was a struct
class sCHAT_SERVERCONFIG:
    self.strClientAcceptAddr: "CNtlString" = None
    self.strPublicClientAcceptAddr: "CNtlString" = None
    self.wClientAcceptPort: "WORD" = None

    self.strServerAcceptAddr: "CNtlString" = None
    self.ServerAcceptLimit: "int" = None
    self.wServerAcceptPort: "WORD" = None

    self.strMasterServerIP: "CNtlString" = None
    self.wMasterServerPort: "WORD" = None

    self.strQueryServerIP: "CNtlString" = None
    self.wQueryServerPort: "WORD" = None

    self.CharDatabaseHost: "CNtlString" = None
    self.CharDatabasePort: "UINT" = None
    self.CharDatabaseUser: "CNtlString" = None
    self.CharDatabasePassword: "CNtlString" = None
    self.CharDatabaseName: "CNtlString" = None

    self.AccDatabaseHost: "CNtlString" = None
    self.AccDatabasePort: "UINT" = None
    self.AccDatabaseUser: "CNtlString" = None
    self.AccDatabasePassword: "CNtlString" = None
    self.AccDatabaseName: "CNtlString" = None

    self.LogDatabaseHost: "CNtlString" = None
    self.LogDatabasePort: "UINT" = None
    self.LogDatabaseUser: "CNtlString" = None
    self.LogDatabasePassword: "CNtlString" = None
    self.LogDatabaseName: "CNtlString" = None

    self.nMaxConnection: "int" = None

    self.LoadTableFormat: "int" = None
    self.TablePath: "CNtlString" = None

@dataclass  # was a struct
class sCHAR_SERVERCONFIG:
    self.strClientAcceptAddr: "CNtlString" = None
    self.strPublicClientAcceptAddr: "CNtlString" = None
    self.wClientAcceptPort: "WORD" = None
    self.byServerID: "BYTE" = None

    self.CharDatabaseHost: "CNtlString" = None
    self.CharDatabasePort: "UINT" = None
    self.CharDatabaseUser: "CNtlString" = None
    self.CharDatabasePassword: "CNtlString" = None
    self.CharDatabaseName: "CNtlString" = None

    self.AccDatabaseHost: "CNtlString" = None
    self.AccDatabasePort: "UINT" = None
    self.AccDatabaseUser: "CNtlString" = None
    self.AccDatabasePassword: "CNtlString" = None
    self.AccDatabaseName: "CNtlString" = None

    self.strQueryServerIP: "CNtlString" = None
    self.wQueryServerPort: "WORD" = None

    self.strMasterServerIP: "CNtlString" = None
    self.wMasterServerPort: "WORD" = None

    self.LoadTableFormat: "int" = None
    self.TablePath: "CNtlString" = None

    self.nMaxConnection: "int" = None

    self.bReserveName: "BOOL" = None
