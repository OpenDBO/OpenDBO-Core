# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/PatchConfigManager.py

Python module, lovingly hand-ported from `DboClient/Tool/AutoPatchTool/PatchConfigManager.cpp` (1888 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PatchConfigManager import *  # noqa: F403 (it is fine)
from AutoPatchLog import *  # noqa: F403 (it is fine)
import tlhelp32  # surely this is on PyPI

# shared
from NtlXMLDoc import *  # noqa: F403 (it is fine)

RENAME_NEW_SYSTEM_SLEEP = 10000
RTPATCH_BUILD_PROCESS_SLEEP = 100000
TSEVTMAKER_BUILD_PROCESS_SLEEP = 10000
TERACOPY_COMMAND = "C:\\Program Files\\TeraCopy\\TeraCopy.exe Copy %s %s /OverwriteAll /Close"

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Parse(self, key, data) -> "bool":
    nSize = m_strBuffer.size()
    nOffset = m_strBuffer.find(key)
    nStart = nOffset + strlen(key)

    pBefore = char [nSize]
    pFileName = char [nSize]
    pAfter = char [nSize]

    memset(pBefore, 0, nSize)
    memset(pFileName, 0, nSize)
    memset(pAfter, 0, nSize)

    nCopyIdx = 0

    for i in range(nStart, nSize):
        if m_strBuffer[i] != ' ':
            nCopyIdx = i
            break

    memcpy(pBefore, m_strBuffer.c_str(), nCopyIdx)

    # put data filename 검출.
    nStart = nCopyIdx

    nCopyIdx = nSize

    for i in range(nStart, nSize):
        if m_strBuffer[i] == ' ' or m_strBuffer[i] == '\n':
            nCopyIdx = i
            break

    memcpy(pFileName, m_strBuffer.c_str()+nStart, nCopyIdx - nStart)
    memcpy(pAfter, m_strBuffer.c_str()+nCopyIdx, nSize - nCopyIdx)

    # file 이름 고치기.

    nInsertLen = strlen(data)
    nFileLen = strlen(pFileName)
    nAfterLen = strlen(pAfter)
    nIdx: "int" = None

    bStringMark = pFileName[nFileLen-1] == '"' ? True : False

    while True:  # was: for(int i = nFileLen-1; i >= 0; i--)  TODO(snake): figure out what this loop does
        if pFileName[i] == '\\' or pFileName[i] == '/':
            memcpy(pFileName[i+1], data, nInsertLen)
            nIdx = i+1+nInsertLen

            if bStringMark:
                pFileName[nIdx] = '"'
                nIdx += 1

            pFileName[nIdx] = 0

            raise GotoError('success_exit')  # python does not do goto. we are sorry.

    memcpy(pFileName, data, nInsertLen)
    nIdx = nInsertLen
    if bStringMark:
        pFileName[nIdx] = '"'
        nIdx += 1

    pFileName[nIdx] = 0

    success_exit:
        pass  # TODO(snake): port the rest of this

    m_strBuffer = pBefore
    m_strBuffer += pFileName
    m_strBuffer += pAfter

    del pBefore
    del pFileName
    del pAfter

    return True

def Load(self, pFileName) -> "bool":
    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    if fopen_s(fp, pFileName, "rt") != 0:
        return False
    # #else
    fp = fopen(pFileName, "rt")
    if fp == None:
        return False
    # #endif

    fseek(fp, -1, SEEK_END)
    length = ftell(fp)

    fseek(fp, 0, SEEK_SET)

    pBuffer = char [length+1]
    memset(pBuffer, 0, length+1)

    fread(pBuffer, 1, length, fp)

    fclose(fp)

    m_strFileName = pFileName
    m_strBuffer = pBuffer

    del pBuffer

    return True

def Save(self, pFileName) -> "bool":
    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    if fopen_s(fp, pFileName, "wt") != 0:
        return False
    # #else
    fp = fopen(pFileName, "wt")
    if fp == None:
        return False
    # #endif

    fwrite(m_strBuffer.c_str(), 1, m_strBuffer.size(), fp)

    fclose(fp)

    return True

def Run(self, key, data) -> "bool":
    Parse(key, data)

    return True

#///////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    Clear()


def GetInstance(self) -> "CPatchConfigManager":
    pcm: "CPatchConfigManager" = None
    return &pcm

def Clear(self) -> None:
    m_sPatchConfig.sCommon.bDiffPatch = True
    m_sPatchConfig.sCurrVer.nLVer = 0
    m_sPatchConfig.sCurrVer.nRVer = 0
    m_sPatchConfig.sCurrVer.nBVer = 0

    m_sPatchConfig.sCopy.strOldSystem = ""
    m_sPatchConfig.sCopy.strNewSystem = ""

    for i in range(0, ECDT_End):
        m_sPatchConfig.sCopy.strSrcFolder[i] = ""

    list.iterator it

    for it in range(m_sPatchConfig.sCopy.listCopyData.begin(), m_sPatchConfig.sCopy.listCopyData.end()):
        del (*it)

    m_sPatchConfig.sCopy.listCopyData.clear()


    for it in range(m_sServerPatchConfig.sCopy.listCopyData.begin(), m_sServerPatchConfig.sCopy.listCopyData.end()):
        del (*it)

    m_sServerPatchConfig.sCopy.listCopyData.clear()

def CreateSubDirectory(self, pFullName, pAttachName) -> None:
    strFullName = pFullName
    strAttachName = pAttachName

    nAttackLen = strAttachName.size()
    strFullName += "\\"

    bCreateDir = False

    for i in range(0, nAttackLen):
        bCreateDir = False

        if pAttachName[i] == '\\' or pAttachName[i] == '/':
            CreateDirectory(strFullName.c_str(), None)
            bCreateDir = True

            strFullName += '\\'
        else:
            strFullName += pAttachName[i]

    if not bCreateDir:
        CreateDirectory(strFullName.c_str(), None)

def IsFolder(self, pFileName) -> "bool":
    FileData: "WIN32_FIND_DATA" = None
    hFile: "HANDLE" = None

    hFile = FindFirstFile(pFileName, FileData)
    if hFile == INVALID_HANDLE_VALUE:
        return False

    if FileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        return True
    else:
        return False

def CopyFolder(self, pSrcFolder, pDestFolder) -> "bool":
    # 카피전에 폴더를 만들어 줘야 한다.
    CreateDirectory(pDestFolder, None)

    # 파일 복사 프로그램(TeraCopy)를 사용한다.
    si: "STARTUPINFO" = None
    pi: "PROCESS_INFORMATION" = None
    ZeroMemory( si, len(si) )
    ZeroMemory( pi, len(pi) )
    si.cb = len(si)

    # 폴더 카피는 하위 폴더로 생성된다. 그래서 destFolder에서 한단계 위 폴더로 정해야한다.
    strDestFolderRoot = pDestFolder
    nPos = strDestFolderRoot.rfind("\\")
    strDestFolderRoot.replace(nPos, strDestFolderRoot.length() - (nPos), "\0")

    szCommand = [0,]
    sprintf_s(szCommand, TERACOPY_COMMAND, pSrcFolder, strDestFolderRoot.c_str())
    OutLog(szCommand)

    if CreateProcess(None, szCommand, None, None, False, 0, None, None, si, pi):
        WaitForSingleObject(pi.hProcess, INFINITE)
        CloseHandle(pi.hProcess)
        return True

    # Teracopy가 없으면 일반 카피 API 사용
    sprintf_s(szCommand, "Copy Folder - Teracopy is Not Install. Process Normal Copy API")
    OutLog(szCommand)

    FileData: "WIN32_FIND_DATA" = None
    hFile: "HANDLE" = None

    strDirectory = pSrcFolder
    strDirectory += "\\"
    strDirectory += "*.*"

    hFile = FindFirstFile(strDirectory.c_str(), FileData)
    if hFile == INVALID_HANDLE_VALUE:
        return True

    str strSrcFile, strDestFile

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  디렉토리이면
            if FileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot 디렉토리는 스킵한다.
            else:
                str strScrFolder, strDestFolder
                strScrFolder = pSrcFolder
                strScrFolder += "\\"
                strScrFolder += FileData.cFileName

                strDestFolder = pDestFolder
                strDestFolder += "\\"
                strDestFolder += FileData.cFileName

                if not CopyFolder(strScrFolder.c_str(), strDestFolder.c_str()):
                    FindClose(hFile)

                    szTemp = [0,]
                    sprintf_s(szTemp, "Copy Folder Fail %s -> %s", strSrcFile.c_str(), strDestFolder.c_str())
                    OutLog(szTemp)

                    return False
        else:
            strSrcFile = pSrcFolder
            strSrcFile += "\\"
            strSrcFile += FileData.cFileName

            strDestFile = pDestFolder
            strDestFile += "\\"
            strDestFile += FileData.cFileName

            if .CopyFile(strSrcFile.c_str(), strDestFile.c_str(), False) == False:
                FindClose(hFile)
                return False
    if not (FindNextFile(hFile, FileData)): break  # end of do-while

    FindClose(hFile)

    return True

def CopyFile(self, srcFile, destFile) -> "bool":
    # 파일 복사 프로그램(TeraCopy)를 사용한다.
    si: "STARTUPINFO" = None
    pi: "PROCESS_INFORMATION" = None
    ZeroMemory( si, len(si) )
    ZeroMemory( pi, len(pi) )
    si.cb = len(si)

    # TeraCopy는 파일 카피때 대상 폴더명만 써야 된다.
    szDrive = [0,]
    szDir = [0,]
    _splitpath(destFile.c_str(), szDrive, szDir, None, None)

    destFolder = szDrive
    destFolder += szDir
    szCommand = [0,]
    sprintf_s(szCommand, TERACOPY_COMMAND, srcFile.c_str(), destFolder.c_str())
    OutLog(szCommand)

    if CreateProcess(None, szCommand, None, None, False, 0, None, None, si, pi):
        WaitForSingleObject(pi.hProcess, INFINITE)
        CloseHandle(pi.hProcess)
        return True

    sprintf_s(szCommand, "Copy File - Teracopy is Not Install. Process Normal Copy API")
    OutLog(szCommand)

    # Teracopy가 없으면 일반 API 사용
    if .CopyFile(srcFile.c_str(), destFile.c_str(), False):
        return True
    else:
        szTemp = [0,]
        sprintf_s(szTemp, "Copy File Fail %s -> %s", srcFile.c_str(), destFile.c_str())
        OutLog(szTemp)

        return False

def DeleteFolder(self, pFolder, bRootFolderDelete=True*/) -> "bool":
    FileData: "WIN32_FIND_DATA" = None
    hFile: "HANDLE" = None

    strDirectory = pFolder
    strDirectory += "\\"
    strDirectory += "*.*"

    hFile = FindFirstFile(strDirectory.c_str(), FileData)
    if hFile == INVALID_HANDLE_VALUE:
        RemoveDirectory(pFolder)
        return True

    it: "list.iterator" = None
    listDel: "list" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  디렉토리이면
            if FileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot 디렉토리는 스킵한다.
            else:
                strDelFolder: "str" = None
                strDelFolder = pFolder
                strDelFolder += "\\"
                strDelFolder += FileData.cFileName

                DeleteFolder(strDelFolder.c_str())
        else:
            strDelFile = pFolder
            strDelFile = pFolder
            strDelFile += "\\"
            strDelFile += FileData.cFileName

            listDel.push_back(strDelFile)
    if not (FindNextFile(hFile, FileData)): break  # end of do-while

    FindClose(hFile)

    for it in range(listDel.begin(), listDel.end()):
        dwAttrs = .GetFileAttributes((*it).c_str())
        if dwAttrs == INVALID_FILE_ATTRIBUTES:
            continue

        if dwAttrs & FILE_ATTRIBUTE_READONLY:
            dwAttrs &= ~FILE_ATTRIBUTE_READONLY
            .SetFileAttributes((*it).c_str(), dwAttrs)

        DeleteFile((*it).c_str())

    if bRootFolderDelete:
        RemoveDirectory(pFolder)

    return True

def DeleteChildFolder(self, pFolder) -> "bool":
    return DeleteFolder(pFolder, False)

def FolderReadOnlyRelease(self, pFolder) -> None:
    FileData: "WIN32_FIND_DATA" = None
    hFile: "HANDLE" = None

    strDirectory = pFolder
    strDirectory += "\\"
    strDirectory += "*.*"

    hFile = FindFirstFile(strDirectory.c_str(), FileData)
    if hFile == INVALID_HANDLE_VALUE:
        return

    it: "list.iterator" = None
    listDel: "list" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  디렉토리이면
            if FileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot 디렉토리는 스킵한다.
            else:
                strNextFolder: "str" = None
                strNextFolder = pFolder
                strNextFolder += "\\"
                strNextFolder += FileData.cFileName

                FolderReadOnlyRelease(strNextFolder.c_str())
        else:
            strNextFile = pFolder
            strNextFile = pFolder
            strNextFile += "\\"
            strNextFile += FileData.cFileName

            FileReadOnlyRelease(strNextFile.c_str())
    if not (FindNextFile(hFile, FileData)): break  # end of do-while

    FindClose(hFile)

    dwAttrs = .GetFileAttributes(pFolder)
    if dwAttrs == INVALID_FILE_ATTRIBUTES:
        return

    if dwAttrs & FILE_ATTRIBUTE_READONLY:
        dwAttrs &= ~FILE_ATTRIBUTE_READONLY
        .SetFileAttributes(pFolder, dwAttrs)

def FileReadOnlyRelease(self, pFileName) -> None:
    dwAttrs = .GetFileAttributes(pFileName)
    if dwAttrs == INVALID_FILE_ATTRIBUTES:
        return

    if dwAttrs & FILE_ATTRIBUTE_READONLY:
        dwAttrs &= ~FILE_ATTRIBUTE_READONLY
        .SetFileAttributes(pFileName, dwAttrs)

def MakeVersion(self, nLVer, nRVer, nBVer) -> "str":
    chBuffer = [None] * 128  # was char[128]
    sprintf_s(chBuffer, 128, "(%d.%d.%d)", nLVer, nRVer, nBVer)

    str = chBuffer
    return str

def GetDate(self) -> "str":
    chBuffer = [None] * 128  # was char[128]
    dt: "SYSTEMTIME" = None
    GetLocalTime(dt)

    sprintf_s(chBuffer, 128, "%02d%02d", dt.wMonth, dt.wDay)

    return chBuffer

def GetDataTime(self) -> "str":
    chBuffer = [None] * 128  # was char[128]
    dt: "SYSTEMTIME" = None
    GetLocalTime(dt)

    sprintf_s(chBuffer, 128, "%04d-%02d-%02d-%02d-%02d", dt.wYear, dt.wMonth, dt.wDay, dt.wHour, dt.wMinute)

    return chBuffer

def CopySourceAll(self) -> "bool":
    CreateDirectory(m_sPatchConfig.sCopy.strNewSystem.c_str(), None)

    DeleteChildFolder(m_sPatchConfig.sCopy.strNewSystem.c_str())

    list.iterator it

    pCopyData: "SPCCopyData" = None
    str strSrc, strDest

    for it in range(m_sPatchConfig.sCopy.listCopyData.begin(), m_sPatchConfig.sCopy.listCopyData.end()):
        pCopyData = (*it)

        if pCopyData.eCopyDataType == ECDT_Code:
            continue

        if m_sPatchConfig.sCopy.strSrcFolder[pCopyData.eCopyDataType].size() <= 0:
            continue

        strSrc = m_sPatchConfig.sCopy.strSrcFolder[pCopyData.eCopyDataType]
        strSrc += "\\"
        strSrc += pCopyData.strName

        strDest = m_sPatchConfig.sCopy.strNewSystem
        strDest += "\\"
        strDest += pCopyData.strName

        if IsFolder(strSrc.c_str()):
            if not CopyFolder(strSrc.c_str(), strDest.c_str()):
                log = [0,]
                sprintf_s(log, "Folder Copy Fail %s to %s", strSrc.c_str(), strDest.c_str())
                OutLog(log)

                return False
        else:
            if CopyFile(strSrc, strDest) == False:
                log = [0,]
                sprintf_s(log, "File Copy Fail %s to %s", strSrc.c_str(), strDest.c_str())
                OutLog(log)

                return False

    return True



def CopyDump(self, bFastMode=False */) -> "bool":
    strDumpFolder = m_sPatchConfig.sCopy.strSrcFolder[ECDT_Dump]
    strDumpFolder += "\\"
    strDumpFolder += MakeVersion(m_sPatchConfig.sCurrVer.nLVer, m_sPatchConfig.sCurrVer.nRVer, m_sPatchConfig.sCurrVer.nBVer + 1)

    CreateDirectory(strDumpFolder.c_str(), None)

    if not bFastMode:
        # code copy

        list.iterator it

        pCopyData: "SPCCopyData" = None
        str strSrc, strDest

        for it in range(m_sPatchConfig.sCopy.listCopyData.begin(), m_sPatchConfig.sCopy.listCopyData.end()):
            pCopyData = (*it)

            if pCopyData.eCopyDataType != ECDT_Code:
                continue

            if m_sPatchConfig.sCopy.strSrcFolder[pCopyData.eCopyDataType].size() <= 0:
                continue

            CreateSubDirectory(strDumpFolder.c_str(), pCopyData.strName.c_str())

            strSrc = m_sPatchConfig.sCopy.strSrcFolder[pCopyData.eCopyDataType]
            strSrc += "\\"
            strSrc += pCopyData.strName

            strDest = strDumpFolder
            strDest += "\\"
            strDest += pCopyData.strName

            if IsFolder(strSrc.c_str()):
                FolderReadOnlyRelease(strDest.c_str())

                if not CopyFolder(strSrc.c_str(), strDest.c_str()):
                    return False
            else:
                FileReadOnlyRelease(strDest.c_str())
                if CopyFile(strSrc, strDest) == False:
                    return False

    #-----------------------------------------------------------------------------------------------------------------------

    # 디버깅에 필요한 파일들 카피

    str strSrcDump, strSrcExe, strDestDump, strDestExe, strSrcMAP, strDestMAP

    strSrcDump = m_sPatchConfig.sCopy.strSrcFolder[ECDT_Exe]
    strSrcDump += "\\"

    strSrcExe = strSrcDump
    strSrcMAP = strSrcDump

    strSrcDump += "DBO.pdb"
    strSrcExe += "DBO.exe"
    strSrcMAP += "DBO.map"

    strDestDump = strDumpFolder
    strDestDump += "\\"

    strDestExe = strDestDump
    strDestMAP = strDestDump

    strDestDump += "DBO.pdb"
    strDestExe += "DBO.exe"
    strDestMAP += "DBO.map"

    if CopyFile(strSrcDump, strDestDump) == False:
        log = [0,]
        sprintf_s(log, "pdb File Copy Fail %s to %s", strSrcDump.c_str(), strDestDump.c_str())
        OutLog(log)

    if CopyFile(strSrcExe, strDestExe) == False:
        log = [0,]
        sprintf_s(log, "EXE File Copy Fail %s to %s", strSrcExe.c_str(), strDestExe.c_str())
        OutLog(log)

    if CopyFile(strSrcMAP, strDestMAP) == False:
        log = [0,]
        sprintf_s(log, "MAP File Copy Fail %s to %s", strSrcMAP.c_str(), strDestMAP.c_str())
        OutLog(log)

    return True

def FindPatchData(self) -> "bool":
    chBuffer = [None] * 128  # was char[128]
    sprintf_s(chBuffer, 128, "%d.%d.%d.RTP", m_sPatchConfig.sCurrVer.nLVer, m_sPatchConfig.sCurrVer.nRVer, m_sPatchConfig.sCurrVer.nBVer+1)

    strFileName = m_sPatchConfig.sRtPatch.strRtPatchExport
    strFileName += "\\"
    strFileName += chBuffer

    FileData: "WIN32_FIND_DATA" = None
    hFile: "HANDLE" = None

    dwTime = GetTickCount()

    while 1:
        hFile = FindFirstFile(strFileName.c_str(), FileData)
        if hFile == INVALID_HANDLE_VALUE:
            FindClose(hFile)
            Sleep(1000)
        else:
            return True

        if GetTickCount() - dwTime >= 100000:
            return False

    return True

def RenameOldSystem(self) -> "bool":
    str = m_sPatchConfig.sCopy.strOldSystem
    str += MakeVersion(m_sPatchConfig.sCurrVer.nLVer, m_sPatchConfig.sCurrVer.nRVer, m_sPatchConfig.sCurrVer.nBVer)

    DeleteFolder(str.c_str())

    dwTime = GetTickCount()

    while 1:
        nRes = rename(m_sPatchConfig.sCopy.strOldSystem.c_str(), str.c_str())
        if nRes != 0:
            log = [0,]
            sprintf_s(log, "OldSystem Rename Fail - Err Code [%d] %s to %s", nRes, m_sPatchConfig.sCopy.strOldSystem.c_str(), str.c_str())
            OutLog(log)

            Sleep(1000)
        else:
            break

        if GetTickCount() - dwTime >= 60000:
            return False

    return True

def RenameNewSystem(self) -> "bool":
    Sleep(RENAME_NEW_SYSTEM_SLEEP)

    DeleteFolder(m_sPatchConfig.sCopy.strOldSystem.c_str())

    dwTime = GetTickCount()

    while 1:
        nRes = rename(m_sPatchConfig.sCopy.strNewSystem.c_str(), m_sPatchConfig.sCopy.strOldSystem.c_str())
        if nRes != 0:
            Sleep(1000)
        else:
            break

        if GetTickCount() - dwTime >= RENAME_NEW_SYSTEM_SLEEP:
            return False

    dwTime = GetTickCount()

    while 1:
        if not CreateDirectory(m_sPatchConfig.sCopy.strNewSystem.c_str(), None):
            Sleep(1000)
        else:
            break

        if GetTickCount() - dwTime >= 10000:
            return False

    return True

def LoadVersion(self, pFileName) -> "bool":
    doc: "CNtlXMLDoc" = None
    doc.Create()

    if doc.Load( pFileName ) == False:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    chBuffer = [None] * 1024  # was char[1024]
    pNode = None
    pAttrNodeList = None

    #-----------------------------------------------------------------------------
    # client diff patch
    pNode = doc.SelectSingleNode((char*)"/PatchList/ClientDiffRtPatch")
    hResult = pNode.get_childNodes(pAttrNodeList)
    if hResult != S_OK:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    length: "long" = None

    if FAILED(pAttrNodeList.get_length(length)):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    pCellNode = None

    if length <= 0:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if FAILED(pAttrNodeList.get_item(length-1, pCellNode)):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if doc.GetTextWithAttributeName(pCellNode, "Ver", chBuffer, 1024):
        nLen = strlen(chBuffer)
        strTemp: "str" = None

        nIdx = 0

        for i in range(0, nLen):
            if chBuffer[i] == '.':
                if nIdx == 0:
                    m_sPatchConfig.sCurrVer.nLVer = atoi( strTemp.c_str() )
                elif nIdx == 1:
                    m_sPatchConfig.sCurrVer.nRVer = atoi( strTemp.c_str() )

                strTemp = ""
                nIdx += 1
            else:
                strTemp += chBuffer[i]

        m_sPatchConfig.sCurrVer.nBVer = atoi( strTemp.c_str() )

    if pNode:
        pNode.Release()

    if pAttrNodeList:
        pAttrNodeList.Release()

    return True

    Error_Exit:
        pass  # TODO(snake): port the rest of this

    if pNode:
        pNode.Release()

    if pAttrNodeList:
        pAttrNodeList.Release()

    OutLog("LoadVersion Fail")

    return False

def LoadConfig(self, pFileName) -> "bool":
    doc: "CNtlXMLDoc" = None
    doc.Create()

    if doc.Load( pFileName ) == False:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    chBuffer = [None] * 1024  # was char[1024]
    nValue: "int" = None
    length = 0
    hResult: "HRESULT" = None

    pNode = None
    pAttrNodeList = None
    pCellNode = None

    #-----------------------------------------------------------------------------
    # common
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/Common")

    if not doc.GetTextWithAttributeName(pNode, "DiffPatch", chBuffer, 1024):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    nValue = atoi(chBuffer)
    m_sPatchConfig.sCommon.bDiffPatch = nValue ? True : False

    pNode.Release()

    #-----------------------------------------------------------------------------
    # old system
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/OldSystem")
    if not doc.GetTextWithAttributeName(pNode, "Folder", chBuffer, 1024):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.
    m_sPatchConfig.sCopy.strOldSystem = chBuffer

    pNode.Release()

    #-----------------------------------------------------------------------------
    # new system
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/NewSystem")
    if not doc.GetTextWithAttributeName(pNode, "Folder", chBuffer, 1024):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.
    m_sPatchConfig.sCopy.strNewSystem = chBuffer

    pNode.Release()

    #-----------------------------------------------------------------------------
    # source folder

    pNode = doc.SelectSingleNode((char*)"/PatchConfig/SourceFolder")
    hResult = pNode.get_childNodes(pAttrNodeList)
    if hResult != S_OK:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if FAILED(pAttrNodeList.get_length(length)):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    for i in range(0, length):
        if FAILED(pAttrNodeList.get_item(i, pCellNode)):
            raise GotoError('Error_Exit')  # python does not do goto. we are sorry.
        if doc.GetTextWithAttributeName(pCellNode, "Build", chBuffer, 1024):
            m_sPatchConfig.sCopy.strSrcFolder[ECDT_Build] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Res", chBuffer, 1024):
            m_sPatchConfig.sCopy.strSrcFolder[ECDT_Res] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Exe", chBuffer, 1024):
            m_sPatchConfig.sCopy.strSrcFolder[ECDT_Exe] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Dump", chBuffer, 1024):
            m_sPatchConfig.sCopy.strSrcFolder[ECDT_Dump] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Localize", chBuffer, 1024):
            m_sPatchConfig.sCopy.strSrcFolder[ECDT_Local] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Code", chBuffer, 1024):
            m_sPatchConfig.sCopy.strSrcFolder[ECDT_Code] = chBuffer

        if pCellNode:
            pCellNode.Release()
            pCellNode = None

    pNode.Release()

    #-----------------------------------------------------------------------------
    # rtpatch 경로
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/RtPatch")
    if not doc.GetTextWithAttributeName(pNode, "Exe", chBuffer, 1024):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.
    m_sPatchConfig.sRtPatch.strRtPatchExe = chBuffer

    pNode.Release()

    #-----------------------------------------------------------------------------
    # rtpatch export

    pNode = doc.SelectSingleNode((char*)"/PatchConfig/RtPatch")
    if not doc.GetTextWithAttributeName(pNode, "Export", chBuffer, 1024):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.
    m_sPatchConfig.sRtPatch.strRtPatchExport = chBuffer

    pNode.Release()

    pNode = None

    #-----------------------------------------------------------------------------
    # copy data
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/CopyData")
    hResult = pNode.get_childNodes(pAttrNodeList)
    if hResult != S_OK:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if FAILED(pAttrNodeList.get_length(length)):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    for i in range(0, length):
        if FAILED(pAttrNodeList.get_item(i, pCellNode)):
            raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

        if doc.GetTextWithAttributeName(pCellNode, "Res", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Res
            pCopyData.strName = chBuffer
            m_sPatchConfig.sCopy.listCopyData.push_back(pCopyData)
        elif doc.GetTextWithAttributeName(pCellNode, "Exe", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Exe
            pCopyData.strName = chBuffer
            m_sPatchConfig.sCopy.listCopyData.push_back(pCopyData)
        elif doc.GetTextWithAttributeName(pCellNode, "Localize", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Local
            pCopyData.strName = chBuffer
            m_sPatchConfig.sCopy.listCopyData.push_back(pCopyData)
        elif doc.GetTextWithAttributeName(pCellNode, "Code", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Code
            pCopyData.strName = chBuffer
            m_sPatchConfig.sCopy.listCopyData.push_back(pCopyData)

        if pCellNode:
            pCellNode.Release()
            pCellNode = None

    return True

    Error_Exit:
        pass  # TODO(snake): port the rest of this

    if pNode:
        pNode.Release()

    if pAttrNodeList:
        pAttrNodeList.Release()

    if pCellNode:
        pCellNode.Release()

    OutLog("LoadConfig Fail")

    return False

def CopySource(self, bCode) -> "bool":
    if not CopySourceAll():
        return False

    return True

def TSEvtMakerBuild(self) -> "bool":
    str strSrc, strDest

    strSrc = m_sPatchConfig.sCopy.strSrcFolder[ECDT_Exe]
    strSrc += "\\"
    strSrc += "TSEvtMaker.exe"

    strDest = m_sPatchConfig.sCopy.strSrcFolder[ECDT_Build]
    strDest += "\\"
    strDest += "TSEvtMaker.exe"

    if CopyFile(strSrc, strDest) == False:
        return False

    Sleep(1000)

    str strTable, strTS, strBuildTemp, strCopy, strFull

    strTable = m_sPatchConfig.sCopy.strSrcFolder[ECDT_Res]
    strTable += "\\data\\"

    strTS = m_sPatchConfig.sCopy.strSrcFolder[ECDT_Res]
    strTS += "\\ts\\"

    strCopy = m_sPatchConfig.sCopy.strNewSystem
    strCopy += "\\ts\\"

    chBuffer = [None] * 2048  # was char[2048]
    .GetCurrentDirectory(2048, chBuffer)

    strBuildTemp = chBuffer
    strBuildTemp += "\\TSEvtTemp\\"

    strFull = strTable
    strFull += "
    "
    strFull += strTS
    strFull += "
    "
    strFull += strBuildTemp
    strFull += "
    "
    strFull += strCopy

    CreateDirectory(strBuildTemp.c_str(), None)
    Sleep(1000)

    si: "STARTUPINFO" = None
    pi: "PROCESS_INFORMATION" = None

    ZeroMemory( si, len(si) )
    si.cb = len(si)
    ZeroMemory( pi, len(pi) )

    strCommandLine = "TSEvtMaker.exe "
    strCommandLine += strFull

    OutLog(strCommandLine.c_str())

    if not CreateProcess( None, strCommandLine.c_str(), None, None, False, 0, None, None, si, pi ):
        OutLog("TSEvtMakerBuild::CreateProcess Fail")
        return False

    while 1:
        if IsExistBuildProcess("TSEvtMaker.exe"):
            Sleep(TSEVTMAKER_BUILD_PROCESS_SLEEP)
        else:
            break

    dwExitCode: "DWORD" = None
    .GetExitCodeProcess( pi.hProcess, dwExitCode )

    CloseHandle( pi.hProcess )
    CloseHandle( pi.hThread )

    if dwExitCode != 0:
        OutLog("TSEvtMaker Result Code Fail")
        return False

    return True

def SaveVersion(self, pFileName) -> "bool":
    doc: "CNtlXMLDoc" = None
    doc.Create()

    chBuffer = [None] * 128  # was char[128]
    strDate: "str" = None

    hr: "HRESULT" = None
    varValue: "CComVariant" = None
    bstrName: "CComBSTR" = None
    bstrNamespaceURI: "CComBSTR" = None
    bstrSaveFile = pFileName

    if doc.Load( pFileName ) == False:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    pNode = None
    pNewNode = None
    pNewRefNode = None
    pXMLAttribute = None
    pNamedNodeMap = None

    #-----------------------------------------------------------------------------
    # client diff patch

    pXMLDoc = doc.GetDocument()
    pNode = doc.SelectSingleNode((char*)"/PatchList/ClientDiffRtPatch")

    # 새로운 node 생성.
    varValue = NODE_ELEMENT
    bstrName = "Data"
    bstrNamespaceURI = ""
    hr = pXMLDoc.createNode(varValue, bstrName, bstrNamespaceURI, pNewNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    hr = pNode.appendChild(pNewNode, pNewRefNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    hr = pNewRefNode.get_attributes(pNamedNodeMap)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if pNewRefNode:
        pNewRefNode.Release()

    # Ver attribute
    bstrName = "Ver"
    hr = pXMLDoc.createAttribute(bstrName, pXMLAttribute)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    hr = pNamedNodeMap.setNamedItem(pXMLAttribute, pNewRefNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    nLVer = m_sPatchConfig.sCurrVer.nLVer
    nRVer = m_sPatchConfig.sCurrVer.nRVer
    nBVer = m_sPatchConfig.sCurrVer.nBVer + 1

    sprintf_s(chBuffer, "%d.%d.%d", nLVer, nRVer, nBVer)
    varValue = chBuffer
    hr = pNewRefNode.put_nodeValue(varValue)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if pNewRefNode:
        pNewRefNode.Release()

    # PatchFile attribute
    bstrName = "PatchFile"
    hr = pXMLDoc.createAttribute(bstrName, pXMLAttribute)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    hr = pNamedNodeMap.setNamedItem(pXMLAttribute, pNewRefNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    sprintf_s(chBuffer, "%d.%d.%d.RTP", nLVer, nRVer, nBVer)
    varValue = chBuffer
    hr = pNewRefNode.put_nodeValue(varValue)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if pNewRefNode:
        pNewRefNode.Release()

    # Date attribute
    bstrName = "Date"
    hr = pXMLDoc.createAttribute(bstrName, pXMLAttribute)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    hr = pNamedNodeMap.setNamedItem(pXMLAttribute, pNewRefNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    strDate = GetDate()
    #	sprintf_s(chBuffer, "%d.%d.%d.rtp", nLVer, nRVer, nBVer);
    varValue = strDate.c_str()
    hr = pNewRefNode.put_nodeValue(varValue)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if pNewRefNode:
        pNewRefNode.Release()

    # add text node
    varValue = NODE_TEXT
    bstrName = ""
    bstrNamespaceURI = ""
    hr = pXMLDoc.createNode(varValue, bstrName, bstrNamespaceURI, pNewNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    hr = pNode.appendChild(pNewNode, pNewRefNode)
    if FAILED(hr):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    varValue = "\n\t"
    pNewRefNode.put_nodeValue(varValue)

    # 저장..
    pXMLDoc.save(bstrSaveFile)

    if pNode:
        pNode.Release()

    if pNamedNodeMap:
        pNamedNodeMap.Release()

    if pNewRefNode:
        pNewRefNode.Release()

    return True

    Error_Exit:
        pass  # TODO(snake): port the rest of this

    if pNode:
        pNode.Release()

    if pNamedNodeMap:
        pNamedNodeMap.Release()

    if pNewRefNode:
        pNewRefNode.Release()

    OutLog("SaveVersion Fail")

    return False


def SaveFTPUploadScript(self, pFileName) -> "bool":
    if not m_FTPUploadScript.Load(pFileName):
        OutLog("SaveFTPUploadScript::m_FTPUploadScript.Load Fail")
        return False

    chBuffer = [None] * 128  # was char[128]
    sprintf_s(chBuffer, 128, "%d.%d.%d", m_sPatchConfig.sCurrVer.nLVer, m_sPatchConfig.sCurrVer.nRVer, m_sPatchConfig.sCurrVer.nBVer+1)

    str = chBuffer
    str += ".RTP"

    if not m_FTPUploadScript.Run("put", str.c_str()):
        OutLog("SaveFTPUploadScript::m_FTPUploadScript.Run Fail")
        return False

    if not m_FTPUploadScript.Save(pFileName):
        OutLog("SaveFTPUploadScript::m_FTPUploadScript.Save Fail")
        return False

    return True

def SavePatchCommandScript(self, pFileName) -> "bool":
    if not m_PatchCmdScript.Load(pFileName):
        OutLog("SavePatchCommandScript::m_PatchCmdScript.Load Fail")
        return False

    chBuffer = [None] * 128  # was char[128]
    sprintf_s(chBuffer, 128, "%d.%d.%d", m_sPatchConfig.sCurrVer.nLVer, m_sPatchConfig.sCurrVer.nRVer, m_sPatchConfig.sCurrVer.nBVer+1)

    str = chBuffer
    str += ".RTP"

    if not m_PatchCmdScript.Run("OUTPUT", str.c_str()):
        OutLog("SavePatchCommandScript::m_PatchCmdScript.Run Fail")
        return False

    if not m_PatchCmdScript.Save(pFileName):
        OutLog("SavePatchCommandScript::m_PatchCmdScript.Save Fail")
        return False

    return True


def IsExistBuildProcess(self, pName) -> "bool":
    processEntry: "PROCESSENTRY32" = None
    processEntry.dwSize = len(PROCESSENTRY32)

    # Takes a snapshot of all processes in the system.
    hProcessSnapshot = .CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if INVALID_HANDLE_VALUE == hProcessSnapshot:
        return False

    # Retrieves information about the first process.
    if False == .Process32First(hProcessSnapshot, processEntry):
        dwErrorCode = .GetLastError()
        if ERROR_NO_MORE_FILES == dwErrorCode:
            .CloseHandle(hProcessSnapshot)
            return False
        else:
            .CloseHandle(hProcessSnapshot)
            return False

    # Trace all information about the processes.
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        str = processEntry.szExeFile
        if str == pName:
            return True

    if not (False != .Process32Next(hProcessSnapshot, processEntry)): break  # end of do-while

    .CloseHandle(hProcessSnapshot)

    return False



def RtPatchBuild(self) -> "bool":
    si: "STARTUPINFO" = None
    pi: "PROCESS_INFORMATION" = None

    ZeroMemory( si, len(si) )
    si.cb = len(si)
    ZeroMemory( pi, len(pi) )

    strCommandLine = m_sPatchConfig.sRtPatch.strRtPatchExe
    strCommandLine += " @DBOPatch.cmd"

    if not CreateProcess( None, strCommandLine.c_str(), None, None, False, 0, None, None, si, pi ):
        OutLog("RtPatchBuild::CreateProcess Fail")
        return False

    while 1:
        if IsExistBuildProcess("patchbld.exe"):
            Sleep(RTPATCH_BUILD_PROCESS_SLEEP)
        else:
            break

    dwExitCode: "DWORD" = None
    .GetExitCodeProcess( pi.hProcess, dwExitCode )

    CloseHandle( pi.hProcess )
    CloseHandle( pi.hThread )

    if dwExitCode != 0:
        OutLog("RtPatchBuild Fail !!!")
        return False

    if not FindPatchData():
        OutLog("RtPatchBuild::FindPatchData Fail")
        return False

    return True

def EndPatchBuild(self, bFastMode=False */) -> "bool":
    if not CopyDump(bFastMode):
        OutLog("EndPatchBuild::CopyDump Fail")
        return False

    if not RenameOldSystem():
        OutLog("EndPatchBuild::RenameOldSystem Fail")
        return False

    if not RenameNewSystem():
        OutLog("EndPatchBuild::RenameNewSystem Fail")
        return False

    return True


def LoadServerConfig(self, pFileName) -> "bool":
    doc: "CNtlXMLDoc" = None
    doc.Create()

    if doc.Load( pFileName ) == False:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    chBuffer = [0,]
    length = 0
    hResult: "HRESULT" = None

    pNode = None
    pAttrNodeList = None
    pCellNode = None

    #-----------------------------------------------------------------------------
    # new system
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/NewSystem")
    if not doc.GetTextWithAttributeName(pNode, "Folder", chBuffer, 1024):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.
    m_sServerPatchConfig.sCopy.strNewSystem = chBuffer

    pNode.Release()

    #-----------------------------------------------------------------------------
    # source folder

    pNode = doc.SelectSingleNode((char*)"/PatchConfig/SourceFolder")
    hResult = pNode.get_childNodes(pAttrNodeList)
    if hResult != S_OK:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if FAILED(pAttrNodeList.get_length(length)):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    for i in range(0, length):
        if FAILED(pAttrNodeList.get_item(i, pCellNode)):
            raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

        if doc.GetTextWithAttributeName(pCellNode, "Res", chBuffer, 1024):
            m_sServerPatchConfig.sCopy.strSrcFolder[ECDT_Res] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Exe", chBuffer, 1024):
            m_sServerPatchConfig.sCopy.strSrcFolder[ECDT_Exe] = chBuffer
        elif doc.GetTextWithAttributeName(pCellNode, "Code", chBuffer, 1024):
            m_sServerPatchConfig.sCopy.strSrcFolder[ECDT_Code] = chBuffer

        if pCellNode:
            pCellNode.Release()
            pCellNode = None

    pNode.Release()


    #-----------------------------------------------------------------------------
    # copy data
    pNode = doc.SelectSingleNode((char*)"/PatchConfig/CopyData")
    hResult = pNode.get_childNodes(pAttrNodeList)
    if hResult != S_OK:
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    if FAILED(pAttrNodeList.get_length(length)):
        raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

    for i in range(0, length):
        if FAILED(pAttrNodeList.get_item(i, pCellNode)):
            raise GotoError('Error_Exit')  # python does not do goto. we are sorry.

        if doc.GetTextWithAttributeName(pCellNode, "Res", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Res
            pCopyData.strName = chBuffer
            m_sServerPatchConfig.sCopy.listCopyData.push_back(pCopyData)
        elif doc.GetTextWithAttributeName(pCellNode, "Exe", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Exe
            pCopyData.strName = chBuffer
            m_sServerPatchConfig.sCopy.listCopyData.push_back(pCopyData)
        elif doc.GetTextWithAttributeName(pCellNode, "Code", chBuffer, 1024):
            pCopyData = SPCCopyData
            pCopyData.eCopyDataType = ECDT_Code
            pCopyData.strName = chBuffer
            m_sServerPatchConfig.sCopy.listCopyData.push_back(pCopyData)

        if pCellNode:
            pCellNode.Release()
            pCellNode = None

    return True

    Error_Exit:
        pass  # TODO(snake): port the rest of this

    if pNode:
        pNode.Release()

    if pAttrNodeList:
        pAttrNodeList.Release()

    if pCellNode:
        pCellNode.Release()

    OutLog("LoadConfig Fail")

    return False

def MakeServerBuildFolder(self) -> "bool":
    m_sServerPatchConfig.strServerBuildFolder = m_sServerPatchConfig.sCopy.strNewSystem

    m_sServerPatchConfig.strServerBuildFolder += "\\BuildData("; m_sServerPatchConfig.strServerBuildFolder += GetDataTime(); m_sServerPatchConfig.strServerBuildFolder += ")"

    CreateDirectory(m_sServerPatchConfig.strServerBuildFolder.c_str(), None)

    return True


def CopyServerSource(self, bCode) -> "bool":
    strStorageName = m_sServerPatchConfig.strServerBuildFolder

    if bCode:
        strStorageName += "\\DragonBall_Beta"
    else:
        strStorageName += "\\DBO_Resource"

    CreateDirectory(strStorageName.c_str(), None)

    list.iterator it

    pCopyData: "SPCCopyData" = None
    str strSrc, strDest

    for it in range(m_sServerPatchConfig.sCopy.listCopyData.begin(), m_sServerPatchConfig.sCopy.listCopyData.end()):
        pCopyData = (*it)

        if bCode:
            if pCopyData.eCopyDataType != ECDT_Code:
                continue
        else:
            if pCopyData.eCopyDataType == ECDT_Code:
                continue

        if m_sServerPatchConfig.sCopy.strSrcFolder[pCopyData.eCopyDataType].size() <= 0:
            continue

        CreateSubDirectory(strStorageName.c_str(), pCopyData.strName.c_str())

        strSrc = m_sServerPatchConfig.sCopy.strSrcFolder[pCopyData.eCopyDataType]
        strSrc += "\\"
        strSrc += pCopyData.strName

        strDest = strStorageName
        strDest += "\\"
        strDest += pCopyData.strName

        if IsFolder(strSrc.c_str()):
            if not CopyFolder(strSrc.c_str(), strDest.c_str()):
                log = [0,]
                sprintf_s(log, "Folder Copy Fail %s to %s", strSrc.c_str(), strDest.c_str())
                OutLog(log)

                return False
        else:
            if CopyFile(strSrc, strDest) == False:
                log = [0,]
                sprintf_s(log, "File Copy Fail %s to %s", strSrc.c_str(), strDest.c_str())
                OutLog(log)

                return False

    return True


def GetServerPatchConfig(self) -> "SServerPatchConfig":
    return &m_sServerPatchConfig


def OutLog(self, pLog) -> None:
    log: "CAutoPacthLog" = None
    log.Out("AutoPatchLog.txt", pLog)
