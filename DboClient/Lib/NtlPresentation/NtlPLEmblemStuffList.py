# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEmblemStuffList.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEmblemStuffList.cpp` (184 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLEmblemStuffList import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# gui
from gui_precomp import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)

dEMBLEM_STUFF_FILE_NAME = ".\\script\\emblemstuff.dat"


g_fnCallback_LoadEmblemStuff = None

def LinkLoadEmblemStuff(fn) -> None:
    g_fnCallback_LoadEmblemStuff = fn

def UnLinkLoadEmblemStuff() -> None:
    g_fnCallback_LoadEmblemStuff = None


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CNtlPLEmblemStuffList::Create" )

    LoadScript()

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGuildEmblemMakerGui::Destroy")

    for i in range(0, NUM_EMBLEMTYPE):
        m_mapStuff[i].clear()

    NTL_RETURNVOID()

def LoadScript(self) -> "VOID":
    dEMBLEM_SCRIPT_COMMENT = "//"
    dEMBLEM_SCRIPT_TYPE_A_ITEM = "<EmblemTypeA>"
    dEMBLEM_SCRIPT_TYPE_B_ITEM = "<EmblemTypeB>"
    dEMBLEM_SCRIPT_TYPE_C_ITEM = "<EmblemTypeC>"
    dEMBLEM_SCRIPT_TYPE_END = "<End>"

    pBuffer = None

    if g_fnCallback_LoadEmblemStuff:
        iSize: "RwInt32" = None
        pcData = None

        (*g_fnCallback_LoadEmblemStuff)(dEMBLEM_STUFF_FILE_NAME, (void**)&pcData, iSize)

        if None == pcData:
            DBO_FAIL( "Can not load scprit file of name : " << dEMBLEM_STUFF_FILE_NAME )
            return

        # 占쏙옙占쏙옙 + 1 占쏙옙占쏙옙
        pBuffer = NTL_NEW RwChar[iSize + 1]
        ZeroMemory(pBuffer, len(RwChar) * (iSize + 1))
        memcpy(pBuffer, pcData, len(char) * iSize)
        pBuffer[iSize] = '\0'
    else:
        fp: "FILE" = None
        fopen_s(fp, dEMBLEM_STUFF_FILE_NAME, "r")

        if not fp:
            return

        fseek(fp, 0, SEEK_END)
        iSize = ftell(fp)
        fseek(fp, 0, SEEK_SET)

        pBuffer = NTL_NEW RwChar[iSize+1]
        fread(pBuffer, iSize, 1, fp)
        pBuffer[iSize] = '\0'

        fclose(fp)

    gui.RemoveSpaceForSelfBuffer(pBuffer)

    iEmblemType = EMBLEMTYPE_A
    iNum = 0
    acBuffer = ""

    pSeek = strstr(pBuffer, ";")
    if not pSeek:
        NTL_ARRAY_DELETE(pBuffer)
        return

    while True:
        pSeek += 1

        if strncmp(pSeek, dEMBLEM_SCRIPT_TYPE_B_ITEM, strlen(dEMBLEM_SCRIPT_TYPE_B_ITEM)) == 0:
            iEmblemType = EMBLEMTYPE_B
        elif strncmp(pSeek, dEMBLEM_SCRIPT_TYPE_C_ITEM, strlen(dEMBLEM_SCRIPT_TYPE_C_ITEM)) == 0:
            iEmblemType = EMBLEMTYPE_C
        elif strncmp(pSeek, dEMBLEM_SCRIPT_TYPE_END, strlen(dEMBLEM_SCRIPT_TYPE_END)) == 0:
            break
        else:
            pFindNext = strstr(pSeek, ";")
            strncpy_s(acBuffer, 128, pSeek, pFindNext - pSeek)
            iNum = atoi(acBuffer)

            match iEmblemType:
                case EMBLEMTYPE_A:
                    if m_mapStuff[EMBLEMTYPE_A].find(iNum) == m_mapStuff[EMBLEMTYPE_A].end():
                        m_mapStuff[EMBLEMTYPE_A][iNum] = iNum
                    else:
                        NTL_ASSERT(False, "CNtlPLEmblemStuffList::LoadScript, 'script\\EmblemStuff.dat' Stuff type A have duplication index : " << iNum)
                break
                case EMBLEMTYPE_B:
                    if m_mapStuff[EMBLEMTYPE_B].find(iNum) == m_mapStuff[EMBLEMTYPE_B].end():
                        m_mapStuff[EMBLEMTYPE_B][iNum] = iNum
                    else:
                        NTL_ASSERT(False, "CNtlPLEmblemStuffList::LoadScript, 'script\\EmblemStuff.dat' Stuff type B have duplication index : " << iNum)
                break
                case EMBLEMTYPE_C:
                    if m_mapStuff[EMBLEMTYPE_C].find(iNum) == m_mapStuff[EMBLEMTYPE_C].end():
                        m_mapStuff[EMBLEMTYPE_C][iNum] = iNum
                    else:
                        NTL_ASSERT(False, "CNtlPLEmblemStuffList::LoadScript, 'script\\EmblemStuff.dat' Stuff type C have duplication index : " << iNum)
                break

        pSeek = strstr(pSeek, ";")

    NTL_ARRAY_DELETE(pBuffer)

def GetStuffList(self, eType) -> "MAP_STUFF":
    return &(m_mapStuff[eType])
