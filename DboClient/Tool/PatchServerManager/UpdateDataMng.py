# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/UpdateDataMng.py

Python module, lovingly hand-ported from `DboClient/Tool/PatchServerManager/UpdateDataMng.cpp` (744 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from UpdateDataMng import *  # noqa: F403 (it is fine)
from Log import *  # noqa: F403 (it is fine)
from Utility import *  # noqa: F403 (it is fine)
from NtlZip import *  # noqa: F403 (it is fine)
from MD5ChekSumErrCode import *  # noqa: F403 (it is fine)
from PatchServerManager import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    Delete()

def Create(self, strMngPath) -> "bool":
    if not MakeDirectory( strMngPath ):
        LOG_ERROR( _T("Making the directory is failed. the directory is ") << strMngPath.GetBuffer() )

        return False

    m_strMngPath = strMngPath

    return True

def Delete(self) -> None:
    pass  # TODO(snake): port the rest of this

def BuildRollbackEntryPoint(self) -> "bool":
    strSrcClientFullVerPath = theApp.GetPSMngConfig().GetBuildRootPath()
    AttachBackSlash( strSrcClientFullVerPath )
    strSrcClientFullVerPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
    AttachBackSlash( strSrcClientFullVerPath )
    strSrcClientFullVerPath += _T("*.*")

    strDestClientFullVerPath = m_strMngPath
    AttachBackSlash( strDestClientFullVerPath )
    strDestClientFullVerPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
    AttachBackSlash( strDestClientFullVerPath )
    strDestClientFullVerPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
    AttachBackSlash( strDestClientFullVerPath )

    if not CopyDirectory( strSrcClientFullVerPath, strDestClientFullVerPath ):
        LOG_ERROR( _T("Copying the directory is failed. the source is ") << strSrcClientFullVerPath.GetBuffer() << _T(" the dest is " ) << strDestClientFullVerPath.GetBuffer() )

        return False

    return True

def BuildUpdateData(self) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Configurate the update data") )
    #////////////////////////////////////////////////////////////////////////

    strClientFullVerPath = m_strMngPath
    AttachBackSlash( strClientFullVerPath )
    strClientFullVerPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
    AttachBackSlash( strClientFullVerPath )
    strClientFullVerPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()

    strCurPatchVerListFullPath = strClientFullVerPath
    AttachBackSlash( strCurPatchVerListFullPath )
    strCurPatchVerListFullPath += theApp.GetPSMngConfig().GetBuildCurPatchVerListFileName()

    if not m_clHistory.LoadCurVersionList( strCurPatchVerListFullPath ):
        LOG_ERROR( _T("Loading the m_clHistory.LoadCurVersionList is failed. the path is ") << strCurPatchVerListFullPath.GetBuffer() )

        return False

    strPatchVerListFullPath = theApp.GetPSMngConfig().GetPatchRootPath()
    AttachBackSlash( strPatchVerListFullPath )
    strPatchVerListFullPath += theApp.GetPSMngConfig().GetPatchPatchVerListFileName()

    if not m_clHistory.LoadPatchList( strPatchVerListFullPath, strClientFullVerPath, theApp.GetPSMngConfig().GetPatchRootPath() ):
        LOG_ERROR( _T("Loading the m_clHistory.LoadPatchList is failed. the path is ") << strPatchVerListFullPath.GetBuffer() )

        return False

    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Patch the web data") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        strSrcWebPath = theApp.GetPSMngConfig().GetPatchRootPath()
        AttachBackSlash( strSrcWebPath )
        strSrcWebPath += theApp.GetPSMngConfig().GetPatchWebPath()
        AttachBackSlash( strSrcWebPath )

        strDestWebPath = m_strMngPath
        AttachBackSlash( strDestWebPath )
        strDestWebPath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strDestWebPath )
        strDestWebPath += theApp.GetPSMngConfig().GetPatchWebPath()
        AttachBackSlash( strDestWebPath )

        if not RegisterUpdateFolder( strSrcWebPath, strDestWebPath, False ):
            LOG_ERROR( _T("RegisterUpdateFolder is failed. the source path is ") << strSrcWebPath.GetBuffer() << _T(" the dest path is ") << strDestWebPath.GetBuffer() )

            return False

    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Patch the language data") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        strSrcLngPath = theApp.GetPSMngConfig().GetPatchRootPath()
        AttachBackSlash( strSrcLngPath )
        strSrcLngPath += theApp.GetPSMngConfig().GetPatchLanguagePath()
        AttachBackSlash( strSrcLngPath )

        strDestLngPath = m_strMngPath
        AttachBackSlash( strDestLngPath )
        strDestLngPath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strDestLngPath )
        strDestLngPath += theApp.GetPSMngConfig().GetPatchLanguagePath()
        AttachBackSlash( strDestLngPath )

        if not RegisterUpdateFolder( strSrcLngPath, strDestLngPath, False ):
            LOG_ERROR( _T("RegisterUpdateFolder is failed. the source path is ") << strSrcLngPath.GetBuffer() << _T(" the dest path is ") << strDestLngPath.GetBuffer() )

            return False

    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Patch the patch version list") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        strSrcPVLPath = theApp.GetPSMngConfig().GetPatchRootPath()
        AttachBackSlash( strSrcPVLPath )
        strSrcPVLPath += theApp.GetPSMngConfig().GetPatchPatchVerListFileName()

        strDestPVLPath = m_strMngPath
        AttachBackSlash( strDestPVLPath )
        strDestPVLPath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strDestPVLPath )
        strDestPVLPath += theApp.GetPSMngConfig().GetPatchPatchVerListFileName()

        if not RegisterUpdateFile( strSrcPVLPath, strDestPVLPath, False ):
            LOG_ERROR( _T("RegisterUpdateFolder is failed. the source path is ") << strSrcPVLPath.GetBuffer() << _T(" the dest path is ") << strDestPVLPath.GetBuffer() )

            return False

    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Patch new version launcher") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        pLauncherPatchData = m_clHistory.GetNewVerLauncherRtFull()

        if pLauncherPatchData:
                strLauncherFileName = pLauncherPatchData.GetServerFileName()

                strSrcLauncherPath = theApp.GetPSMngConfig().GetPatchRootPath()
                AttachBackSlash( strSrcLauncherPath )
                strSrcLauncherPath += strLauncherFileName

                strDestLauncherPath = m_strMngPath
                AttachBackSlash( strDestLauncherPath )
                strDestLauncherPath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
                AttachBackSlash( strDestLauncherPath )
                strDestLauncherPath += strLauncherFileName

                if not RegisterUpdateFile( strSrcLauncherPath, strDestLauncherPath, False ):
                    LOG_ERROR( _T("RegisterUpdateFile is failed. the source path is ") << strSrcLauncherPath.GetBuffer() << _T(" the dest path is ") << strDestLauncherPath.GetBuffer() )

                    return False

            strFullPatchFileName = pLauncherPatchData.GetServerFullPathFileName()

            strDestPatchPath = m_strMngPath
            AttachBackSlash( strDestPatchPath )
            strDestPatchPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
            AttachBackSlash( strDestPatchPath )
            strDestPatchPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()

            if not m_clRTPatcher.DoPatch( strFullPatchFileName, strDestPatchPath ):
                pCurPatchVer = m_clHistory.GetCurVerLauncher()
                strCurVer = pCurPatchVer ? pCurPatchVer.Get() : _T("no launcher ver")

                LOG_ERROR( _T("Patching the launcher is failed. the current version is ") << strCurVer.GetBuffer() )

                return False

            pOldPatchVer = m_clHistory.GetCurVerLauncher()
            strOldVer = pOldPatchVer ? pOldPatchVer.Get() : _T("no launcher ver")
            strNewVer = pLauncherPatchData.GetVersion().Get()

            m_clHistory.SetCurVerLauncher( pLauncherPatchData.GetVersion() )

            LOG_OUT( _T("The launcher update from ") << strOldVer.GetBuffer() << _T(" to ") << strNewVer.GetBuffer() )
        else:
            pCurPatchVer = m_clHistory.GetCurVerLauncher()
            strCurVer = pCurPatchVer ? pCurPatchVer.Get() : _T("no launcher ver")

            LOG_OUT( _T("This launcher is the last version. the current version is ") << strCurVer.GetBuffer() )

    #//////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Patch new version client") )
    #//////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        pPatchData = m_clHistory.GetNewVerClientRtDiff()

        if None == pPatchData:
            pCurPatchVer = m_clHistory.GetCurVerClient()
            strCurVer = pCurPatchVer ? pCurPatchVer.Get() : _T("no client ver")

            LOG_OUT( _T("This client is the last version. the current version is ") << strCurVer.GetBuffer() )

        while pPatchData:
                strClientFileName = pPatchData.GetServerFileName()

                strSrcClientPath = theApp.GetPSMngConfig().GetPatchRootPath()
                AttachBackSlash( strSrcClientPath )
                strSrcClientPath += strClientFileName

                strDestClientPath = m_strMngPath
                AttachBackSlash( strDestClientPath )
                strDestClientPath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
                AttachBackSlash( strDestClientPath )
                strDestClientPath += strClientFileName

                if not RegisterUpdateFile( strSrcClientPath, strDestClientPath, False ):
                    LOG_ERROR( _T("RegisterUpdateFile is failed. the source path is ") << strSrcClientPath.GetBuffer() << _T(" the dest path is ") << strDestClientPath.GetBuffer() )

                    return False

            strFullPatchFileName = pPatchData.GetServerFullPathFileName()

            strDestPatchPath = m_strMngPath
            AttachBackSlash( strDestPatchPath )
            strDestPatchPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
            AttachBackSlash( strDestPatchPath )
            strDestPatchPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()

            if not m_clRTPatcher.DoPatch( strFullPatchFileName, strDestPatchPath ):
                pCurPatchVer = m_clHistory.GetCurVerClient()
                strCurVer = pCurPatchVer ? pCurPatchVer.Get() : _T("no client ver")

                LOG_ERROR( _T("Patching the client is failed. the current version is ") << strCurVer.GetBuffer() )

                return False

            pOldPatchVer = m_clHistory.GetCurVerClient()
            strOldVer = pOldPatchVer ? pOldPatchVer.Get() : _T("no client ver")
            strNewVer = pPatchData.GetVersion().Get()

            m_clHistory.SetPatchFileDate( pPatchData.GetDate() )
            m_clHistory.SetCurVerClient( pPatchData.GetVersion() )

            LOG_OUT( _T("The client update from ") << strOldVer.GetBuffer() << _T(" to ") << strNewVer.GetBuffer() )

            pPatchData = m_clHistory.GetNewVerClientRtDiff()

    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Build integrity data") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
            strSrcIBPath = m_strMngPath
            AttachBackSlash( strSrcIBPath )
            strSrcIBPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
            AttachBackSlash( strSrcIBPath )
            strSrcIBPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
            AttachBackSlash( strSrcIBPath )
            strSrcIBPath += theApp.GetPSMngConfig().GetIntegrityBuildFileName()

            strDestIBPatch = m_strMngPath
            AttachBackSlash( strDestIBPatch )
            strDestIBPatch += theApp.GetPSMngConfig().GetBuildUploadDataPath()
            AttachBackSlash( strDestIBPatch )
            strDestIBPatch += theApp.GetPSMngConfig().GetPatchClientFullVerPath()
            AttachBackSlash( strDestIBPatch )
            strDestIBPatch += theApp.GetPSMngConfig().GetIntegrityBuildFileName()

            if not RegisterUpdateFile( strSrcIBPath, strDestIBPatch, True ):
                LOG_ERROR( _T("RegisterUpdateFile is failed. the source path is ") << strSrcIBPath.GetBuffer() << _T(" the dest path is ") << strDestIBPatch.GetBuffer() )

                return False

        strIBFileName = m_strMngPath
        AttachBackSlash( strIBFileName )
        strIBFileName += theApp.GetPSMngConfig().GetBuildRollbackPath()
        AttachBackSlash( strIBFileName )
        strIBFileName += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
        AttachBackSlash( strIBFileName )
        strIBFileName += theApp.GetPSMngConfig().GetIntegrityBuildFileName()

        strIBPath = m_strMngPath
        AttachBackSlash( strIBPath )
        strIBPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
        AttachBackSlash( strIBPath )
        strIBPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
        AttachBackSlash( strIBPath )

        szFileName = [None] * 4096  # was char[4096]
        .WideCharToMultiByte( GetACP(), 0, strIBFileName, -1, szFileName, 4096, None, None )

        szFolderName = [None] * 4096  # was char[4096]
        .WideCharToMultiByte( GetACP(), 0, strIBPath, -1, szFolderName, 4096, None, None )

        if CHECKSUM_SUCCESS != m_clIntegritySys.CheckSumBuild( szFileName, szFolderName ):
            LOG_ERROR( _T("Building the integrity data is failed") )

            return False

    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Composite the init client full version") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        if theApp.GetPSMngConfig().IsInitClientFullVer():
            strSrcDir = m_strMngPath
            AttachBackSlash( strSrcDir )
            strSrcDir += theApp.GetPSMngConfig().GetBuildRollbackPath()
            AttachBackSlash( strSrcDir )
            strSrcDir += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
            AttachBackSlash( strSrcDir )

            strDestDir = m_strMngPath
            AttachBackSlash( strDestDir )
            strDestDir += theApp.GetPSMngConfig().GetBuildUploadDataPath()
            AttachBackSlash( strDestDir )
            strDestDir += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
            AttachBackSlash( strDestDir )

            strSearchDir = strSrcDir + _T("*")

            FindFileData: "WIN32_FIND_DATA" = None
            hFind = INVALID_HANDLE_VALUE

            hFind = FindFirstFile( strSearchDir, FindFileData )

            if INVALID_HANDLE_VALUE == hFind:
                LOG_ERROR( _T("Can not find the source path. the path is ") << strSrcDir.GetBuffer() )

                return False

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    if _T('.') != FindFileData.cFileName[0]:
                        strSrcFullPath = strSrcDir
                        AttachBackSlash( strSrcFullPath )
                        strSrcFullPath += FindFileData.cFileName
                        AttachBackSlash( strSrcFullPath )

                        strDestFullPath = strDestDir
                        AttachBackSlash( strDestFullPath )
                        strDestFullPath += FindFileData.cFileName
                        AttachBackSlash( strDestFullPath )

                        if not RegisterUpdateFolder( strSrcFullPath, strDestFullPath, True ):
                            LOG_ERROR( _T("RegisterUpdateFolder is failed. the source path is ") << strSrcFullPath.GetBuffer() << _T(" the dest path is ") << strDestFullPath.GetBuffer() )

                            FindClose( hFind )

                            return False
                else:
                    strSrcFullPath = strSrcDir
                    AttachBackSlash( strSrcFullPath )
                    strSrcFullPath += FindFileData.cFileName

                    strDestFullPath = strDestDir
                    AttachBackSlash( strDestFullPath )
                    strDestFullPath += FindFileData.cFileName

                    if not RegisterUpdateFile( strSrcFullPath, strDestFullPath, True ):
                        LOG_ERROR( _T("RegisterUpdateFile is failed. the source path is ") << strSrcFullPath.GetBuffer() << _T(" the dest path is ") << strDestFullPath.GetBuffer() )

                        FindClose( hFind )

                        return False
            while FindNextFile( hFind, FindFileData ) != 0:

                FindClose( hFind )

    return True

def RunUpdateData(self) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Composite the update data") )
    #////////////////////////////////////////////////////////////////////////

    it = m_defUpdateFileList.begin()

    nCurCnt = 0
    nTotalCnt = m_defUpdateFileList.size()

    while True:  # was: for(; it != m_defUpdateFileList.end(); ++it)  TODO(snake): figure out what this loop does
        nCurCnt += 1

        sFileInfo = it.second

        LOG_OUT( _T("The file, ") << sFileInfo.strDestPath.GetBuffer() << _T(", is compositing ... ") << nCurCnt << _T(" / ") << nTotalCnt )

        if sFileInfo.bZip:
            szSrcPath = [None] * 4096  # was char[4096]
            .WideCharToMultiByte( GetACP(), 0, sFileInfo.strSrcPath, -1, szSrcPath, 4096, None, None )

            szDestPath = [None] * 4096  # was char[4096]
            .WideCharToMultiByte( GetACP(), 0, sFileInfo.strDestPath, -1, szDestPath, 4096, None, None )

            if not MakeDirectory( sFileInfo.strDestPath ):
                LOG_ERROR( _T("Making the directory is failed. the directory is ") << sFileInfo.strDestPath.GetBuffer() )

                return False

            SetFileAttributes( sFileInfo.strDestPath, FILE_ATTRIBUTE_NORMAL )
            while not DeleteFile( sFileInfo.strDestPath ):
                break

            if not CopyFile( sFileInfo.strSrcPath, sFileInfo.strDestPath, False ):
                continue

            szOldDir = [None] * 4096  # was TCHAR[4096]
            GetCurrentDirectory( 4096, szOldDir )
            LOG_OUT(_T("GetCurrentDirectory = ") << szOldDir)

            if not SetCurrentDirectory( GetSplitPath( sFileInfo.strDestPath ) ):
                LOG_ERROR( _T("SetCurrentDirectory is failed. the path is ") << GetSplitPath( sFileInfo.strDestPath ).GetBuffer() )

                return False

            szFileName = [None] * 1024  # was char[1024]
            .WideCharToMultiByte( GetACP(), 0, GetSplitFileName( sFileInfo.strDestPath ), -1, szFileName, 4096, None, None )

            szZipFileName = [None] * 1024  # was char[1024]
            strcpy_s( szZipFileName, szFileName )
            strcat_s( szZipFileName, 1024, ".zip" )

            zip: "CNtlZip" = None
            if not zip.OpenZip( szZipFileName, False ):
                SetCurrentDirectory( szOldDir )

                LOG_ERROR( _T("Open the zip file is failed. the path is ") << szZipFileName )

                return False

            if not zip.AddFileToZip( szFileName, False ):
                SetCurrentDirectory( szOldDir )

                LOG_ERROR( _T("Adding the file is failed. the file is ") << szFileName )

                return False

            SetCurrentDirectory( szOldDir )

            SetFileAttributes( sFileInfo.strDestPath, FILE_ATTRIBUTE_NORMAL )
            while not DeleteFile( sFileInfo.strDestPath ):
                break
        else:
            if not MakeDirectory( sFileInfo.strDestPath ):
                LOG_ERROR( _T("Making the directory is failed. the directorty is ") << sFileInfo.strDestPath.GetBuffer() )

                return False

            SetFileAttributes( sFileInfo.strDestPath, FILE_ATTRIBUTE_NORMAL )
            while not DeleteFile( sFileInfo.strDestPath ):
                break

            .CopyFile( sFileInfo.strSrcPath, sFileInfo.strDestPath, False )

    return True

def FinishUpdateData(self) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    LOG_OUT( _T("Backup the origin client data") )
    #////////////////////////////////////////////////////////////////////////

    if True:  # scoped block (python does not have those, so here is an if)
        strBackupBackupPath = theApp.GetPSMngConfig().GetBuildRootPath()
        AttachBackSlash( strBackupBackupPath )
        strBackupBackupPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
        strBackupBackupPath += _T("_backup")

        DeleteDirectory( strBackupBackupPath )

        strBackupPath = theApp.GetPSMngConfig().GetBuildRootPath()
        AttachBackSlash( strBackupPath )
        strBackupPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()

        if not MoveDirectory( strBackupPath + _T("/*.*"), strBackupBackupPath + _T("/") ):
            LOG_ERROR( _T("Moving the directory is failed. the source file is ") << strBackupPath.GetBuffer() << _T(" the dest file is ") << strBackupBackupPath.GetBuffer())

            return False

        strNewClientPath = m_strMngPath
        AttachBackSlash( strNewClientPath )
        strNewClientPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
        AttachBackSlash( strNewClientPath )
        strNewClientPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()

        if not MoveDirectory( strNewClientPath + _T("/*.*"), strBackupPath + _T("/") ):
            LOG_ERROR( _T("Moving the directory is failed. the source file is ") << strNewClientPath.GetBuffer() << _T(" the dest file is ") << strBackupPath.GetBuffer() )

            return False

        strBackupUpdatePath = theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strBackupUpdatePath )

        strNewUpdatePath = m_strMngPath
        AttachBackSlash( strNewUpdatePath )
        strNewUpdatePath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strNewUpdatePath )
        strNewUpdatePath += _T("*.*")

        if not MoveDirectory( strNewUpdatePath, strBackupUpdatePath ):
            LOG_ERROR( _T("Moving the directory is failed. the source file is ") << strNewUpdatePath.GetBuffer() << _T(" the dest file is ") << strBackupUpdatePath.GetBuffer() )

            return False

        DeleteDirectory( m_strMngPath )

        strSrcUpload = theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strSrcUpload )
        strSrcUpload += _T("*.*")

        strDestUpload = theApp.GetPSMngConfig().GetPatchRootPath()
        AttachBackSlash( strDestUpload )

        if not CopyDirectory( strSrcUpload, strDestUpload ):
            LOG_ERROR( _T("Copying the directory is failed. the source is ") << strSrcUpload.GetBuffer() << _T(" the dest is " ) << strDestUpload.GetBuffer() )

            return False

    return True

def MessageProc(self, eMsg, pData) -> None:
    if eEVENT_PATCH_START_NFY == eMsg:
        pEvtData = pData

        strSrcFullPath = m_strMngPath
        AttachBackSlash( strSrcFullPath )
        strSrcFullPath += theApp.GetPSMngConfig().GetBuildRollbackPath()
        AttachBackSlash( strSrcFullPath )
        strSrcFullPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
        AttachBackSlash( strSrcFullPath )
        strSrcFullPath += pEvtData.strPatchFileName

        strDestFullPath = m_strMngPath
        AttachBackSlash( strDestFullPath )
        strDestFullPath += theApp.GetPSMngConfig().GetBuildUploadDataPath()
        AttachBackSlash( strDestFullPath )
        strDestFullPath += theApp.GetPSMngConfig().GetBuildClientFullVerPath()
        AttachBackSlash( strDestFullPath )
        strDestFullPath += pEvtData.strPatchFileName

        if not RegisterUpdateFile( strSrcFullPath, strDestFullPath, True ):
            LOG_ERROR( _T("RegisterUpdateFile is failed. the source path is ") << strSrcFullPath.GetBuffer() << _T(" the dest path is ") << strDestFullPath.GetBuffer() )

            pEvtData.bBreak = True

def RegisterUpdateFile(self, strSrcPath, strDestPath, bZip) -> "bool":
    sFileInfo: "sFILE_INFO" = None
    sFileInfo.bZip = bZip
    sFileInfo.strSrcPath = strSrcPath
    sFileInfo.strDestPath = strDestPath

    m_defUpdateFileList[sFileInfo.strSrcPath] = sFileInfo

    return True

def RegisterUpdateFolder(self, strSrcPath, strDestPath, bZip) -> "bool":
    strSrcDir = strSrcPath
    strDestDir = strDestPath

    strSearchDir = strSrcDir + _T("*")

    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE

    hFind = FindFirstFile( strSearchDir, FindFileData )

    if INVALID_HANDLE_VALUE == hFind:
        LOG_ERROR( _T("Can not find the source path. the path is ") << strSrcDir.GetBuffer() )

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            if _T('.') != FindFileData.cFileName[0]:
                strSrcFullPath = strSrcDir
                AttachBackSlash( strSrcFullPath )
                strSrcFullPath += FindFileData.cFileName
                AttachBackSlash( strSrcFullPath )

                strDestFullPath = strDestDir
                AttachBackSlash( strDestFullPath )
                strDestFullPath += FindFileData.cFileName
                AttachBackSlash( strDestFullPath )

                if not RegisterUpdateFolder( strSrcFullPath, strDestFullPath, bZip ):
                    LOG_ERROR( _T("RegisterUpdateFolder is failed. the source path is ") << strSrcFullPath.GetBuffer() << _T(" the dest path is ") << strDestFullPath.GetBuffer() )

                    FindClose( hFind )

                    return False
        else:
            strSrcFullPath = strSrcDir
            AttachBackSlash( strSrcFullPath )
            strSrcFullPath += FindFileData.cFileName

            strDestFullPath = strDestDir
            AttachBackSlash( strDestFullPath )
            strDestFullPath += FindFileData.cFileName

            if not RegisterUpdateFile( strSrcFullPath, strDestFullPath, bZip ):
                LOG_ERROR( _T("RegisterUpdateFile is failed. the source path is ") << strSrcFullPath.GetBuffer() << _T(" the dest path is ") << strDestFullPath.GetBuffer() )

                FindClose( hFind )

                return False
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True
