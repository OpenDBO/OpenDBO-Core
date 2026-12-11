# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusConfig.cpp` (707 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusConfig.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venusconfig import *  # noqa: F403 (it is fine)

from rpworld import *  # noqa: F403 (it is fine)

from ..venusgrid import *  # noqa: F403 (it is fine)

from OptionDialog import *  # noqa: F403 (it is fine)
from VenusDefine import *  # noqa: F403 (it is fine)
from VenusFramework import *  # noqa: F403 (it is fine)

def __init__(self):
    m_nCurrentLayer = 0
    m_nEditMode = EDIT_MODE_MOVE

    m_fEditMoveSpeed = 0.01
    m_fEditRotateSpeed = 1.10
    m_fEditScaleSpeed = 0.02

    m_bShowUpdateNews = False

    m_fTimeSpeed = 1.
    m_bTimePause = False
    m_bTimeRepeat = True

    m_bShowGrid = True
    m_bShowTerrain = True
    m_bShowSky = True

    m_bUseAmbient = True
    m_AmbientColor.red = m_AmbientColor.green = m_AmbientColor.blue = 0.5

    m_bUseLight = True
    m_nLightType = rpLIGHTSPOTSOFT
    m_LightColor.red = m_LightColor.green = m_LightColor.blue = 1.
    m_vLightDirection.x = m_vLightDirection.z = 0.
    m_vLightDirection.y = -1

    m_fLightRadius = 30.
    m_fLightConeAngle = 45.

    m_strClumpTexturePath = ".\\Textures\\Effect\\Mesh\\"
    m_strClumpPath = "Object\\Effect"
    m_strAnimationPath = "Object\\Effect"
    m_strUvAnimationPath = "Object\\Effect"
    m_strEffectTexturePath = "Textures\\Effect"
    m_strSoundPath = "sound"
    # the editor needs a world to hold the camera and lights; a small map of the client, unless Config.txt names another
    m_strWorldPath = "\\world\\dbo_battle_001"

    # Ball Speed
    m_fEventBallSpeed = 10.
    m_fEventBallLifeTime = 2.

    m_fAutoSaveMaxTime = 300.

    m_strAppName = "Venus "
    m_strAppName += VERSION_VENUS

    m_D3DFillMode = D3DFILL_SOLID

    m_BackGroundColor.red = m_BackGroundColor.green = m_BackGroundColor.blue = 150
    m_BackGroundColor.alpha = 255

    m_bRenderBoundingSphere = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetInstance(self) -> "CVenusConfig":
    config: "CVenusConfig" = None
    return config

def SetMainDirectory(self) -> None:
    SetCurrentDirectory(m_strMainPath.c_str())


def Load(self) -> None:
    pFile: "FILE" = None
    pFile = fopen("TOOL\\VenusData\\Config.txt", "rt")

    if pFile == None:
        return

    char cTemp[1024], cHead[1024]
    ZeroMemory(cTemp, len(cTemp))
    ZeroMemory(cHead, len(cHead))

    ZeroMemory(cTemp, len(cTemp))
    fscanf(pFile, "%s %s", cTemp, cHead)
    if _stricmp(cHead, "RESOURCE") != 0:
        fclose(pFile)
        return

    READ_VERSION: "int" = None
    ZeroMemory(cTemp, len(cTemp))
    fscanf(pFile, "%s %d", cTemp, READ_VERSION)

    ZeroMemory(cTemp, len(cTemp))
    fscanf(pFile, "%s", cTemp)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "GRID") == 0:
            LoadGrid(pFile)
        elif _stricmp(cTemp, "TIME") == 0:
            LoadTime(pFile)
        elif _stricmp(cTemp, "DYMMY") == 0:
            LoadDummy(pFile)
        elif _stricmp(cTemp, "LIGHT") == 0:
            LoadLight(pFile)
        elif _stricmp(cTemp, "EVENT") == 0:
            LoadEvent(pFile)
        elif _stricmp(cTemp, "PATH") == 0:
            LoadPath(pFile)

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)

    fclose(pFile)

    m_bShowUpdateNews = False

#------------------------------------------------------------------
#	FuncName	: LoadGrid
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def LoadGrid(self, pFile) -> None:
    cTemp = [0,]
    cHead = [0,]
    nTileCount = 0
    fGridWidth = 0.0

    fscanf(pFile, "%s", cHead)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "GRID_COUNT") == 0:
            fscanf(pFile, "%d", nTileCount)
            CVenusGrid.GetInstance().SetTileCount(nTileCount)
        elif _stricmp(cTemp, "GRID_WIDTH") == 0:
            fscanf(pFile, "%f", fGridWidth)
            CVenusGrid.GetInstance().SetGridWidth(fGridWidth)
        elif _stricmp(cTemp, "BACK_COLOR") == 0:
            int red, green, blue
            fscanf(pFile, "%d %d %d", red, green, blue)
            m_BackGroundColor.red = red
            m_BackGroundColor.green = green
            m_BackGroundColor.blue = blue
            m_BackGroundColor.alpha = 255
            CVenusFramework.GetInstance().SetBackGroundColor(m_BackGroundColor)

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)

#------------------------------------------------------------------
#	FuncName	: SaveGrid
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def LoadTime(self, pFile) -> None:
    cTemp = [0,]
    cHead = [0,]

    fscanf(pFile, "%s", cHead)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "TIME_SPEED") == 0:
            fscanf(pFile, "%f", m_fTimeSpeed)
        elif _stricmp(cTemp, "TIME_PAUSE") == 0:
            fscanf(pFile, "%d", m_bTimePause)
        elif _stricmp(cTemp, "TIME_REPEAT") == 0:
            fscanf(pFile, "%d", m_bTimeRepeat)

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)

#------------------------------------------------------------------
#	FuncName	: LoadDummy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def LoadDummy(self, pFile) -> None:
    cTemp = [0,]
    cHead = [0,]

    fscanf(pFile, "%s", cHead)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "SHOW_GRID") == 0:
            fscanf(pFile, "%d", m_bShowGrid)
        elif _stricmp(cTemp, "SHOW_SKY") == 0:
            fscanf(pFile, "%d", m_bShowSky)
        elif _stricmp(cTemp, "SHOW_TERRAIN") == 0:
            fscanf(pFile, "%d", m_bShowTerrain)

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)

#------------------------------------------------------------------
#	FuncName	: LoadLight
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def LoadLight(self, pFile) -> None:
    cTemp = [0,]
    cHead = [0,]

    fscanf(pFile, "%s", cHead)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "USE_AMBIENT") == 0:
            fscanf(pFile, "%d", m_bUseAmbient)
        elif _stricmp(cTemp, "AMBIENT_COLOR") == 0:
            fscanf(pFile, "%f %f %f", m_AmbientColor.red, m_AmbientColor.green, m_AmbientColor.blue)
        elif _stricmp(cTemp, "USE_LIGHT") == 0:
            fscanf(pFile, "%d", m_bUseLight)
        elif _stricmp(cTemp, "LIGHT_TYPE") == 0:
            fscanf(pFile, "%d", m_nLightType)
        elif _stricmp(cTemp, "LIGHT_COLOR") == 0:
            fscanf(pFile, "%f %f %f", m_LightColor.red, m_LightColor.green, m_LightColor.blue)

        elif _stricmp(cTemp, "LIGHT_RADIUS") == 0:
            fscanf(pFile, "%f", m_fLightRadius)
        elif _stricmp(cTemp, "LIGHT_CONEANGLE") == 0:
            fscanf(pFile, "%f", m_fLightConeAngle)

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)

#------------------------------------------------------------------
#	FuncName	: LoadEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def LoadEvent(self, pFile) -> None:
    cTemp = [0,]
    cHead = [0,]

    fscanf(pFile, "%s", cHead)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "SPEED") == 0:
            fscanf(pFile, "%f", m_fEventBallSpeed)
        elif _stricmp(cTemp, "LIFETIME") == 0:
            fscanf(pFile, "%f", m_fEventBallLifeTime)

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)

#------------------------------------------------------------------
#	FuncName	: LoadLight
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def LoadPath(self, pFile) -> None:
    cTemp = [0,]
    cHead = [0,]

    fscanf(pFile, "%s", cHead)
    while _stricmp(cTemp, "]") != 0:
        if _stricmp(cTemp, "CLUMP_TEXTURE_PATH") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strClumpTexturePath = cHead
        elif _stricmp(cTemp, "CLUMP") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strClumpPath = cHead
        elif _stricmp(cTemp, "ANIMATNION") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strAnimationPath = cHead
        elif _stricmp(cTemp, "UVANIMATION") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strUvAnimationPath = cHead
        elif _stricmp(cTemp, "EFFECT_TEXTURE_PATH") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strEffectTexturePath = cHead
        elif _stricmp(cTemp, "SOUND") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strSoundPath = cHead
        elif _stricmp(cTemp, "WORLD") == 0:
            ZeroMemory(cTemp, len(cTemp))
            fgets(cTemp, 256, pFile)
            GetString(cHead, cTemp)
            m_strWorldPath = cHead

        ZeroMemory(cTemp, len(cTemp))
        fscanf(pFile, "%s", cTemp)


def Save(self) -> None:
    pFile: "FILE" = None
    pFile = fopen("TOOL\\VenusData\\Config.txt", "wt")

    if pFile == None:
        return

    fprintf(pFile, "HEADER \tRESOURCE \n")

    fprintf(pFile, "VERSION %d \n", DATA_VERSION)

    fprintf(pFile, "\n")

    fprintf(pFile, "[ \n")

    SaveGrid(pFile, "\t")
    SaveTime(pFile, "\t")
    SaveDummy(pFile, "\t")
    SaveLight(pFile, "\t")
    SaveEvent(pFile, "\t")
    SavePath(pFile, "\t")

    fprintf(pFile, "] \n")

    fclose(pFile)

#------------------------------------------------------------------
#	FuncName	: SaveGrid
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SaveGrid(self, pFile, strHead) -> None:
    fprintf(pFile, "%sGRID \n", strHead)
    fprintf(pFile, "%s[ \n", strHead)
        fprintf(pFile, "%s\tGRID_COUNT \t%d \n", strHead + "\t", CVenusGrid.GetInstance().GetTileCount())
        fprintf(pFile, "%s\tGRID_WIDTH \t%f \n", strHead + "\t", CVenusGrid.GetInstance().GetGridWidth())
        fprintf(pFile, "%s\tBACK_COLOR \t%d %d %d \n", strHead + "\t", CVenusFramework.GetInstance().GetBackGroundColor().red, CVenusFramework.GetInstance().GetBackGroundColor().green, CVenusFramework.GetInstance().GetBackGroundColor().blue)
    fprintf(pFile, "%s] \n", strHead)
    fprintf(pFile, "\n")

#------------------------------------------------------------------
#	FuncName	: SaveGrid
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SaveTime(self, pFile, strHead) -> None:
    fprintf(pFile, "%sTIME \n", strHead)
    fprintf(pFile, "%s[ \n", strHead)
        fprintf(pFile, "%s\tTIME_SPEED \t%f \n", strHead + "\t", m_fTimeSpeed)
        fprintf(pFile, "%s\tTIME_PAUSE \t%d \n", strHead + "\t", m_bTimePause)
        fprintf(pFile, "%s\tTIME_REPEAT \t%d \n", strHead + "\t", m_bTimeRepeat)
    fprintf(pFile, "%s] \n", strHead)
    fprintf(pFile, "\n")

#------------------------------------------------------------------
#	FuncName	: SaveDummy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SaveDummy(self, pFile, strHead) -> None:
    fprintf(pFile, "%sDYMMY \n", strHead)
    fprintf(pFile, "%s[ \n", strHead)
        fprintf(pFile, "%s\tSHOW_GRID \t%d \n", strHead + "\t", m_bShowGrid)
        fprintf(pFile, "%s\tSHOW_SKY \t%d \n", strHead + "\t", m_bShowSky)
        fprintf(pFile, "%s\tSHOW_TERRAIN \t%d \n", strHead + "\t", m_bShowTerrain)
    fprintf(pFile, "%s] \n", strHead)
    fprintf(pFile, "\n")

#------------------------------------------------------------------
#	FuncName	: SavePath
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SaveLight(self, pFile, strHead) -> None:
    fprintf(pFile, "%sLIGHT \n", strHead)
    fprintf(pFile, "%s[ \n", strHead)
        fprintf(pFile, "%s\tUSE_AMBIENT \t%d \n", strHead + "\t", m_bUseAmbient)
        fprintf(pFile, "%s\tAMBIENT_COLOR \t%f %f %f \n", strHead + "\t", m_AmbientColor.red, m_AmbientColor.green, m_AmbientColor.blue)

        fprintf(pFile, "%s\tUSE_LIGHT \t%d \n", strHead + "\t", m_bUseLight)
        fprintf(pFile, "%s\tLIGHT_TYPE \t%d \n", strHead + "\t", m_nLightType)
        fprintf(pFile, "%s\tLIGHT_COLOR \t%f %f %f \n", strHead + "\t", m_LightColor.red, m_LightColor.green, m_LightColor.blue)

        fprintf(pFile, "%s\tLIGHT_RADIUS \t%f \n", strHead + "\t", m_fLightRadius)
        fprintf(pFile, "%s\tLIGHT_CONEANGLE \t%f \n", strHead + "\t", m_fLightConeAngle)
    fprintf(pFile, "%s] \n", strHead)
    fprintf(pFile, "\n")


#------------------------------------------------------------------
#	FuncName	: SaveEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SaveEvent(self, pFile, strHead) -> None:
    fprintf(pFile, "%sEVENT \n", strHead)
    fprintf(pFile, "%s[ \n", strHead)
        fprintf(pFile, "%s\tSPEED \t%f \n", strHead + "\t", m_fEventBallSpeed)
        fprintf(pFile, "%s\tLIFETIME \t%f\n", strHead + "\t", m_fEventBallLifeTime)
    fprintf(pFile, "%s] \n", strHead)
    fprintf(pFile, "\n")

#------------------------------------------------------------------
#	FuncName	: SaveLight
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SavePath(self, pFile, strHead) -> None:
    fprintf(pFile, "%sPATH \n", strHead)
    fprintf(pFile, "%s[ \n", strHead)
        fprintf(pFile, "%s\tCLUMP_TEXTURE_PATH \t%s \n", strHead + "\t", m_strClumpTexturePath.c_str())
        fprintf(pFile, "%s\tCLUMP \t%s\n", strHead + "\t", m_strClumpPath.c_str())
        fprintf(pFile, "%s\tANIMATNION \t%s \n", strHead + "\t", m_strAnimationPath.c_str())
        fprintf(pFile, "%s\tUVANIMATION \t%s \n", strHead + "\t", m_strUvAnimationPath.c_str())
        fprintf(pFile, "%s\tEFFECT_TEXTURE_PATH \t%s \n", strHead + "\t", m_strEffectTexturePath.c_str())
        fprintf(pFile, "%s\tSOUND \t%s \n", strHead + "\t", m_strSoundPath.c_str())
        fprintf(pFile, "%s\tWORLD \t%s \n", strHead + "\t", m_strWorldPath.c_str())
    fprintf(pFile, "%s] \n", strHead)
    fprintf(pFile, "\n")

#------------------------------------------------------------------
#	FuncName	: GetString
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetString(self, strDest, strSrc) -> None:
    i = 0
    for i in range(0, strlen(strSrc)):
        if strSrc[i] != ' ' and strSrc[i] != '\t':
            break
    strSrc = strSrc[i]

    crpos = strchr(strSrc[i], '\n')
    if crpos:
        *crpos = '\0'

    while True:  # was: for(int i = (int)strlen(strSrc)-1; i >= 0; -- i)  TODO(snake): figure out what this loop does
        if strSrc[i] != ' ' and strSrc[i] != '\t':
            strSrc[i+1] = '\0'
            break
    strcpy(strDest, strSrc)

#------------------------------------------------------------------
#	FuncName	: ShowUpdateNews
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ShowUpdateNews(self) -> None:
    if m_strWinwordPath.empty():
        if not FindWinword(m_strWinwordPath, "C:\\Program Files\\"):
            MessageBox(None, "Word Not Found", "Error", MB_OK)
            return

    si: "STARTUPINFO" = None
    pi: "PROCESS_INFORMATION" = None
    ZeroMemory(si, len(si))
    si.cb = len(si)
    ZeroMemory(pi, len(pi))

    strCommandLine: "CString" = None
    strCommandLine = m_strWinwordPath.c_str()
    strCommandLine += " "
    strCommandLine += "UpdateNews.doc"

    strPath: "CString" = None
    strPath = m_strMainPath.c_str()
    strPath += "\\TOOL\\VenusData\\"
    SetCurrentDirectory(strPath.GetBuffer(0))

    if not CreateProcess(None, strCommandLine.GetBuffer(0), None, None, False, 0, None, None, si, pi):
        SetMainDirectory()
        return
    CloseHandle(pi.hProcess)
    SetMainDirectory()

#------------------------------------------------------------------
#	FuncName	: LoadPath()
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def FindWinword(self, strWinwordPath, path) -> "RwBool":
    strCurDir = [None] * MAX_PATH  # was RwChar[MAX_PATH]
    GetCurrentDirectory(MAX_PATH, strCurDir)

    if not SetCurrentDirectory(path):
        return False

    bResult = SubFindWinword(strWinwordPath)

    SetCurrentDirectory(strCurDir)
    return bResult

def SubFindWinword(self, strWinwordPath) -> "RwBool":
    strCurPath = [None] * MAX_PATH  # was RwChar[MAX_PATH]
    GetCurrentDirectory(MAX_PATH, strCurPath)

    strFullFileName: "str" = None

    FindFileData: "WIN32_FIND_DATA" = None
    hFile = FindFirstFile("*.*", FindFileData)
    if hFile == INVALID_HANDLE_VALUE:
        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strFullFileName = strCurPath
        strFullFileName += "\\"
        strFullFileName += FindFileData.cFileName

        if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  디렉토리이면
            if FindFileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot 디렉토리는 스킵한다.
            else:
                ret = SetCurrentDirectory(strFullFileName.c_str())
                if SubFindWinword(strWinwordPath):
                    return True
        else:
            if _stricmp(FindFileData.cFileName, "winword.exe") == 0:
                strWinwordPath = strFullFileName.c_str()
                return True
    if not (FindNextFile(hFile, FindFileData)): break  # end of do-while

    FindClose(hFile)
    return False
