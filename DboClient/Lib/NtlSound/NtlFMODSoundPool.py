# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlFMODSoundPool.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlFMODSoundPool.cpp` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlFMODSoundPool import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)
from NtlSoundLogic import *  # noqa: F403 (it is fine)


dMAX_SOUNDPOOL_SIZE = 31457280 // 30M (1024 * 1024 * 30 )

CNtlFMODSoundPool* CNtlFMODSoundPool.m_pInstance = None


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_uiFileSize_FMODSound(0)
    ,m_uiFileSize_ResidentPool(0)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self) -> "RwBool":
    NTL_FUNCTION("CNtlFMODSoundPool::CreateInstance")

    if m_pInstance:
        NTL_ASSERT(False, "CNtlFMODSoundPool::CreateInstance, instance already exist")
        NTL_RETURN(False)

    m_pInstance = NTL_NEW CNtlFMODSoundPool

    m_pInstance.LoadResidentPool()

    NTL_RETURN(True)

def DestroyInstance(self) -> "VOID":
    NTL_FUNCTION("CNtlFMODSoundPool::DestroyInstance")

    if not m_pInstance:
        NTL_RETURNVOID()

    it_resident = m_pInstance.m_mapResidentPool.begin()
    while True:  # was: for(; it_resident != m_pInstance->m_mapResidentPool.end() ; ++it_resident)  TODO(snake): figure out what this loop does
        pFMODSound = it_resident.second
        pFMODSound.release()
        pFMODSound = None
    m_pInstance.m_mapResidentPool.clear()

    NTL_DELETE(m_pInstance)

    NTL_RETURNVOID()

def GetFMODSound(self, pcFileName) -> "FMOD.Sound":
    it_resident = m_mapResidentPool.find(pcFileName)
    if it_resident != m_mapResidentPool.end():
        return it_resident.second

    #
    # MAP_FMODSOUND::iterator it_FMOD = m_mapFMODSoundPool.find(pcFileName);
    # if( it_FMOD != m_mapFMODSoundPool.end() )
    # {
    # return it_FMOD->second->pFMODSound;
    # }
    # else
    # {
    # RwUInt32 uiFileSize = NtlGetFileSize(pcFileName);
    # }

    return None

def LoadResidentPool(self) -> "VOID":
    strFullName: "str" = None
    result: "FMOD_RESULT" = None
    mode = d2D_SOUND_MODE
    pFMODSound = None
    char acBuffer[5][256] =
        GSD_SYSTEM_BUTTON_FOCUS,
        GSD_SYSTEM_BUTTON_CLICK,
        GSD_SYSTEM_WINDOW_OPEN,
        GSD_SYSTEM_WINDOW_CLOSE,
        GSD_SYSTEM_KEY_DOWN


    for i in range(0, 5):
        strFullName = CNtlSoundGlobal.m_strFilePath
        strFullName.append( acBuffer[i] )


        if g_fnCallback_LoadSound_from_Memory:
            pData = None
            exinfo: "FMOD_CREATESOUNDEXINFO" = None
            memset(exinfo, 0, len(FMOD_CREATESOUNDEXINFO))
            exinfo.cbsize = len(FMOD_CREATESOUNDEXINFO)

            (*g_fnCallback_LoadSound_from_Memory)(strFullName.c_str(), (void**)&pData, (int*)&exinfo.length)

            if pData:
                mode |= FMOD_OPENMEMORY
                result = CNtlSoundGlobal.m_pFMODSystem.createSound(pData, mode, exinfo, pFMODSound )

                NTL_ARRAY_DELETE( pData )
            else:
                result = FMOD_ERR_MEMORY_CANTPOINT
        else:
            result = CNtlSoundGlobal.m_pFMODSystem.createSound(strFullName.c_str(), mode, 0, pFMODSound )

        if result != FMOD_OK:
            Logic_NtlSoundLog("CNtlFMODSoundPool::LoadResidentPool, fail to create sound of name : ", strFullName.c_str())
            continue

        m_mapResidentPool[ acBuffer[i] ] = pFMODSound
