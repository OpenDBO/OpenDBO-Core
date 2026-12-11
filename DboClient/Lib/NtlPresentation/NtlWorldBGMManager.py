# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBGMManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBGMManager.cpp` (273 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlStringUtil import *  # noqa: F403 (it is fine)

from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLSoundProp import *  # noqa: F403 (it is fine)

from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

using std.ifstream
import fstream  # surely this is on PyPI

from NtlWorldBGMManager import *  # noqa: F403 (it is fine)

g_pNtlWorldBGMManager = None


def __init__(self):
    Create()

def __del__(self):
    Delete()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlWorldBGMManager::HandleEvents")

    if CheckEventsWorldEffectChanged(pMsg):
        pNtlFieldProp = sNTL_FIELD_PROP(pMsg.pData)

        # Same properties, just ignore messages
        if m_IdxBGMTbl != pNtlFieldProp._IdxBGMTbl:
            pName = GetBGMSoundName(pNtlFieldProp._IdxBGMTbl)
            if pName:
                BGMPath = "BGM\\"
                BGMPath += pName

                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.eBGM_Type = BGM_TYPE_LOCAL_THEME
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = BGMPath.c_str()

                if SOUNDRESULT_OK == GetSoundManager().Play( tSoundParam ):
                    m_IdxBGMTbl = pNtlFieldProp._IdxBGMTbl
                    m_hBGM = tSoundParam.hHandle
                else:
                    m_IdxBGMTbl = -1
                    m_hBGM = INVALID_SOUND_HANDLE
            else:
                NTL_TRACE((pNtlFieldProp._IdxBGMTbl == -1), "FIELD BGM ERROR.(" << pNtlFieldProp._IdxBGMTbl << ")")

                GetSoundManager().Stop(m_hBGM)

                m_IdxBGMTbl = -1
                m_hBGM = INVALID_SOUND_HANDLE

        if m_IdxEnvTbl != pNtlFieldProp._IdxEnvTbl:
            pName = GetEnvSoundName(pNtlFieldProp._IdxEnvTbl)
            if pName:
                EnvPath = "BGM\\"
                EnvPath += pName

                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_AMBIENT_MUSIC
                tSoundParam.pcFileName = EnvPath.c_str()
                tSoundParam.bLoop = True

                if SOUNDRESULT_OK == GetSoundManager().Play( tSoundParam ):
                    m_IdxEnvTbl = pNtlFieldProp._IdxEnvTbl
                    m_hEnv = tSoundParam.hHandle
                else:
                    m_IdxEnvTbl = -1
                    m_hEnv = INVALID_SOUND_HANDLE
            else:
                NTL_TRACE((pNtlFieldProp._IdxBGMTbl == -1), "FIELD ENV ERROR.(" << pNtlFieldProp._IdxEnvTbl << ")")

                GetSoundManager().Stop(m_hEnv)

                m_IdxEnvTbl = -1
                m_hEnv = INVALID_SOUND_HANDLE

        CNtlSoundEventGenerator.SendShareBGM_DeleteAllList()
        for i in range(0, 5):
            pName = GetShareSoundName(pNtlFieldProp._IdxShareTbl[i])
            if pName:
                SharePath = "BGM\\"
                SharePath += pName
                CNtlSoundEventGenerator.SendShareBGM_AddList( SharePath.c_str() )
            else:
                NTL_TRACE((pNtlFieldProp._IdxShareTbl[i] == -1), "FIELD SHARE ERROR.(" << pNtlFieldProp._IdxShareTbl[i] << ")")

    NTL_RETURNVOID()

def Create(self) -> None:
    NTL_FUNCTION("CNtlWorldBGMManager::Create")

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED, 0)

    m_IdxBGMTbl = -1
    m_hBGM = INVALID_SOUND_HANDLE

    m_IdxEnvTbl = -1
    m_hEnv = INVALID_SOUND_HANDLE

    NTL_RETURNVOID()

def Delete(self) -> None:
    NTL_FUNCTION("CNtlWorldBGMManager::Delete")

    if m_hBGM != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hBGM)

    if m_hEnv != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hEnv)

    CNtlSoundEventGenerator.SendShareBGM_DeleteAllList()

    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED)

    NTL_RETURNVOID()

def GetBGMSoundName(self, _IdxBGMTbl) -> "RwChar":
    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_BGM"))

    if _IdxBGMTbl != -1:
        it = pSoundFieldProp.m_mapSound.find(_IdxBGMTbl)
        if it != pSoundFieldProp.m_mapSound.end():
            return it.second.c_str()
    return None

def GetEnvSoundName(self, _IdxEnvTbl) -> "RwChar":
    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_ENV"))

    if _IdxEnvTbl != -1:
        it = pSoundFieldProp.m_mapSound.find(_IdxEnvTbl)
        if it != pSoundFieldProp.m_mapSound.end():
            return it.second.c_str()
    return None

def GetShareSoundName(self, _IdxShareTbl) -> "RwChar":
    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_SHARE"))

    if _IdxShareTbl != -1:
        it = pSoundFieldProp.m_mapSound.find(_IdxShareTbl)
        if it != pSoundFieldProp.m_mapSound.end():
            return it.second.c_str()
    return None


def GetBGMSoundIdx(self, pName) -> "RwInt32":
    if strcmp(pName, "NULL"):
        pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_BGM"))

        for p in :MAP_SOUND_IT it = pSoundFieldProp.m_mapSound.begin(); it != pSoundFieldProp.m_mapSound.end(); it += 1:
            if it.second.compare(pName):
                return it.first

    return -1

def GetEnvSoundIdx(self, pName) -> "RwInt32":
    if strcmp(pName, "NULL"):
        pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_ENV"))

        for p in :MAP_SOUND_IT it = pSoundFieldProp.m_mapSound.begin(); it != pSoundFieldProp.m_mapSound.end(); it += 1:
            if it.second.compare(pName):
                return it.first

    return -1

def GetShareSoundIdx(self, pName) -> "RwInt32":
    if strcmp(pName, "NULL"):
        pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_SHARE"))

        for p in :MAP_SOUND_IT it = pSoundFieldProp.m_mapSound.begin(); it != pSoundFieldProp.m_mapSound.end(); it += 1:
            if it.second.compare(pName):
                return it.first

    return -1
