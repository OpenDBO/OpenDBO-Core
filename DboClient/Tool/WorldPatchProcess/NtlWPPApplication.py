# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldPatchProcess/NtlWPPApplication.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldPatchProcess/NtlWPPApplication.cpp` (427 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

import direct  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import errno  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rpid  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rppvs  # surely this is on PyPI
import rpltmap  # surely this is on PyPI
import rprandom  # surely this is on PyPI
import rtcharse  # surely this is on PyPI

from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlWorldPlugin import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)

from NtlSoundManager import *  # noqa: F403 (it is fine)

from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

from NtlPLEventHandler import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)

from NtlWPPApplication import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pNtlPLEventHandler(NULL)
    ,m_pNtlPLVisualManager(None)
,m_pNtlPLPropertyContainer(None)
,m_pNtlPostEffectCamera(None)
,m_pNtlPLWorldEntity(None)
    # do only once
    _getcwd(dGET_WORLD_PARAM().CurWorkingFolderName, 256)
    strcpy(dGET_WORLD_PARAM().CurDefaultTexPath, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().CurDefaultTexPath, "\\texture\\ntlwe\\")

    time = CTime.GetCurrentTime()
    m_strLogFilePath = dGET_WORLD_PARAM().CurWorkingFolderName
    m_strLogFilePath += "\\TOOL\\SABER\\LOG\\"
    m_strLogFilePath += time.Format("%y-%m-%d-%H-%M-%S")
    m_strLogFilePath += "L.log"
    .NtlLogFilePath(RwChar(m_strLogFilePath.c_str()))
    m_strTraceFilePath = dGET_WORLD_PARAM().CurWorkingFolderName
    m_strTraceFilePath += "\\TOOL\\SABER\\LOG\\"
    m_strTraceFilePath += time.Format("%y-%m-%d-%H-%M-%S")
    m_strTraceFilePath += "T.log"
    .NtlTraceInitFilePath(RwChar(m_strTraceFilePath.c_str()))

    .NtlLogFilePrint(" === < SABER > Log Start === ")
    .NtlTraceFilePrint(" === < SABER > Trace Start === ")

    InitPatchLog()

def __del__(self):
    .NtlLogFilePrint(" === < SABER > Log End === ")
    .NtlTraceFilePrint(" === < SABER > Trace End === ")

def AttachPlugin(self) -> "RwBool":
    NTL_FUNCTION("CNtlWPPApplication::AttachPlugin")

    if not RpWorldPluginAttach():
        NTL_RETURN(False)

    if not RpPVSPluginAttach():
        NTL_RETURN(False)

    if not RpRandomPluginAttach():
        NTL_RETURN(False)

    if not RpLtMapPluginAttach():
        NTL_RETURN(False)

    if not RpCollisionPluginAttach():
        NTL_RETURN(False)

    if not RtAnimInitialize():
        NTL_RETURN(False)

    if not RpHAnimPluginAttach():
        NTL_RETURN(False)

    if not RpSkinPluginAttach():
        NTL_RETURN(False)

    if not RpToonPluginAttach():
        NTL_RETURN(False)

    if not RpUserDataPluginAttach():
        NTL_RETURN(False)

    if not RpIdPluginAttach():
        NTL_RETURN(False)

    if not RpMatFXPluginAttach():
        NTL_RETURN(False)

    if not RpUVAnimPluginAttach():
        NTL_RETURN(False)

    if not RpPTankPluginAttach():
        NTL_RETURN(False)

    if not RpPrtStdPluginAttach():
        NTL_RETURN(False)

    if not RpPrtAdvPluginAttach():
        NTL_RETURN(False)

    if not RpNtlAtomicPluginAttach():
        NTL_RETURN(False)

    if not NtlMatExtPluginAttach():
        NTL_RETURN(False)

    if not RpNtlWorldAttach():
        NTL_RETURN(False)

    if not RpNtlWorldMaterialPluginAttach():
        NTL_RETURN(False)

    NTL_RETURN(True)

def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool":
    # profile
    NTL_FUNCTION("CNtlWPPApplication::CreateSubSystem" )

    CNtlApplication.CreateSubSystem(iWidth, iHeight, zBuffer)

    # open the event handler module
    RWS.CEventHandler.Open()
    RWS.CEventHandler.RegisterStreamChunkHandlers()

    # global initialization
    API_PLInit()

    # PL event handler
    m_pNtlPLEventHandler = NTL_NEW CNtlPLEventHandler
    if not m_pNtlPLEventHandler.Create():
        NTL_RETURN(False)

    # visual manager
    m_pNtlPLVisualManager = NTL_NEW CNtlPLVisualManager
    if not m_pNtlPLVisualManager.Create():
        NTL_RETURN(False)

    # active scene manager setting
    CNtlPLSceneManagerFactory.ActiveSceneManager(m_pNtlPLVisualManager)

    GetSoundManager().Init(".\\sound\\", 0.0, 1.0, 1.0, 0.5)

    m_pNtlPLPropertyContainer = NTL_NEW CNtlPLPropertyContainer
    if not m_pNtlPLPropertyContainer.GetInstance().Load():
        NTL_RETURN(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlWEApplication::Destroy" )

    if m_pNtlPLPropertyContainer:
        m_pNtlPLPropertyContainer.GetInstance().Destroy()
        NTL_DELETE(m_pNtlPLPropertyContainer)
        m_pNtlPLPropertyContainer = None

    GetSoundManager().Release()

    if m_pNtlPLVisualManager:
        m_pNtlPLVisualManager.Destroy()
        NTL_DELETE(m_pNtlPLVisualManager)
        m_pNtlPLVisualManager = None

    # PL event handler
    if m_pNtlPLEventHandler:
        m_pNtlPLEventHandler.Destroy()
        NTL_DELETE(m_pNtlPLEventHandler)

    # API_PLInit
    API_PLTerminate()

    # Close the event system
    RWS.CEventHandler.UnRegisterStreamChunkHandlers()
    RWS.CEventHandler.Close()

    CNtlApplication.Destroy()

    NTL_RETURNVOID()

def Update(self, fTime, fElapsedTime) -> "RwBool":
    return True

def TestWorldProject(self, pcWorldFullPath, pNtlWorldParam) -> "RwBool":
    ntlWorldParam: "sNtlWorldParam" = None

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    strcpy(ntlWorldParam.WorldProjectFolderName, pcWorldFullPath)
    strcat(ntlWorldParam.WorldProjectFolderName, "\\")
    if _chdir(ntlWorldParam.WorldProjectFolderName) == -1:
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        DBO_ASSERT(False, "chagne directory failed.")
        return False

    pFileWorldInfo = None
    if fopen_s(pFileWorldInfo, "#######.gwp", "rb") != 0:
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        DBO_ASSERT(False, "chagne directory failed.")
        return False

    LoadFileWorldState(ntlWorldParam, pFileWorldInfo)
    fclose(pFileWorldInfo)

    if pNtlWorldParam:
        *pNtlWorldParam = ntlWorldParam

    if strcmp(ntlWorldParam.WorldVer, dNTL_WORLD_VERSION_OLD):
        return False

    return True

def GetWorldProjectFieldNum(self, pcWorldFullPath) -> "RwInt32":
    ntlWorldParam: "sNtlWorldParam" = None

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    strcpy(ntlWorldParam.WorldProjectFolderName, pcWorldFullPath)
    strcat(ntlWorldParam.WorldProjectFolderName, "\\")
    if _chdir(ntlWorldParam.WorldProjectFolderName) == -1:
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        DBO_ASSERT(False, "chagne directory failed.")
        return 0

    pFileWorldInfo = None
    if fopen_s(pFileWorldInfo, "#######.gwp", "rb") != 0:
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        DBO_ASSERT(False, "chagne directory failed.")
        return 0

    LoadFileWorldState(ntlWorldParam, pFileWorldInfo)
    fclose(pFileWorldInfo)

    if strcmp(ntlWorldParam.WorldVer, dNTL_WORLD_VERSION_OLD):
        return 0

    return ntlWorldParam.WorldFieldNum

def CreateWorldProject(self, pcWorldFullPath, pcLoadVersion, pcSaveVersion) -> "RwBool":
    DestroyWorldProject()

    # chagne directory world project
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, pcWorldFullPath)
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, "\\")
    if _chdir(dGET_WORLD_PARAM().WorldProjectFolderName) == -1:
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        DBO_ASSERT(False, "chagne directory failed.")
        return False

    # world infomation read
    pFileWorldInfo = None
    if fopen_s(pFileWorldInfo, "#######.gwp", "rb") != 0:
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        DBO_ASSERT(False, "chagne directory failed.")
        return False

    LoadFileWorldState(dGET_WORLD_PARAM(), pFileWorldInfo)
    fclose(pFileWorldInfo)

    if strcmp(dGET_WORLD_PARAM().WorldVer, pcLoadVersion):
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    strcpy_s(dGET_WORLD_PARAM().WorldLoadVer, 10, pcLoadVersion)
    strcpy_s(dGET_WORLD_PARAM().WorldSaveVer, 10, pcSaveVersion)

    # chagne directroy working
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # create world entity
    m_pNtlPLWorldEntity = CNtlPLWorldEntity(m_pNtlPLVisualManager.CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    m_pNtlPLWorldEntity.Destroy()
    m_pNtlPLWorldEntity.CreateWorld(CNtlPLGlobal.m_vZeroV3)

    # create camera
    m_pNtlPostEffectCamera = NTL_NEW CNtlPostEffectCamera
    m_pNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    m_pNtlPostEffectCamera.Create(CNtlApplication.GetScreenWidth(), CNtlApplication.GetScreenHeight(), True, dGET_WORLD_PARAM().WorldNearPlane, dGET_WORLD_PARAM().WorldFarPlane)

    RwMatrixSetIdentity(RwFrameGetMatrix(RwCameraGetFrame(m_pNtlPostEffectCamera.GetCamera())))
    RwFrameUpdateObjects(RwCameraGetFrame(m_pNtlPostEffectCamera.GetCamera()))

    CNtlPLGlobal.SetActiveCamera(m_pNtlPostEffectCamera.GetCamera())
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    if m_pNtlPLWorldEntity.GetActiveWorldType() == AW_RWWORLD:
        CNtlWorldLTManager.CreateInstance()
        CNtlWorldLTManager.GetInstance().Create()

    return True

def DestroyWorldProject(self) -> None:
    if m_pNtlPostEffectCamera:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)
        CNtlPLGlobal.SetActiveCamera(None)

        m_pNtlPostEffectCamera.Destroy()
        NTL_DELETE(m_pNtlPostEffectCamera)
        m_pNtlPostEffectCamera = None

    if m_pNtlPLWorldEntity:
        GetSceneManager().DeleteEntity(m_pNtlPLWorldEntity)
        m_pNtlPLWorldEntity = None

def InitPatchLog(self) -> None:
    time = CTime.GetCurrentTime()
    m_strPatchFilePath = dGET_WORLD_PARAM().CurWorkingFolderName
    m_strPatchFilePath += "\\TOOL\\SABER\\LOG\\"
    m_strPatchFilePath += time.Format("%y-%m-%d-%H-%M-%S")
    m_strPatchFilePath += "P.log"

def PrintPatchLog(self, format, *args) -> None:
    dwAttrs = .GetFileAttributes(m_strPatchFilePath.c_str())
    if dwAttrs != INVALID_FILE_ATTRIBUTES:
        if dwAttrs & FILE_ATTRIBUTE_READONLY:
            dwAttrs &= ~FILE_ATTRIBUTE_READONLY
            .SetFileAttributes(m_strPatchFilePath.c_str(), dwAttrs)

    pFile = None
    if fopen_s(pFile, m_strPatchFilePath.c_str(), "a+") != 0:
        return

    args: "va_list" = None
    va_start(args, format)
    vfprintf_s(pFile, format, args)
    va_end(args)

    fclose(pFile)
