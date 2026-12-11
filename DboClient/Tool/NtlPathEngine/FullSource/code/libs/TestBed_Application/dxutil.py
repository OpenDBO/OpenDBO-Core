# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/dxutil.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/dxutil.cpp` (1104 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# File: DXUtil.cpp
#
# Desc: Shortcut macros and functions for using DX objects
#
# Copyright (c) Microsoft Corporation. All rights reserved
#-----------------------------------------------------------------------------
# #ifndef STRICT  (preprocessor? i barely know her)
STRICT = True
# #endif // !STRICT
import windows  # surely this is on PyPI
import mmsystem  # surely this is on PyPI
import tchar  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdarg  # surely this is on PyPI
from DXUtil import *  # noqa: F403 (it is fine)


# #ifdef UNICODE
# typedef HINSTANCE (WINAPI* LPShellExecute)(HWND hwnd, LPCWSTR lpOperation, LPCWSTR lpFile, LPCWSTR lpParameters, LPCWSTR lpDirectory, INT nShowCmd)
# #else
# typedef HINSTANCE (WINAPI* LPShellExecute)(HWND hwnd, LPCSTR lpOperation, LPCSTR lpFile, LPCSTR lpParameters, LPCSTR lpDirectory, INT nShowCmd)
# #endif


# #ifndef UNDER_CE
#-----------------------------------------------------------------------------
# Name: DXUtil_GetDXSDKMediaPathCch()
# Desc: Returns the DirectX SDK media path
#       cchDest is the size in TCHARs of strDest.  Be careful not to
#       pass in sizeof(strDest) on UNICODE builds.
#-----------------------------------------------------------------------------
def DXUtil_GetDXSDKMediaPathCch(strDest, cchDest) -> "HRESULT":
    if strDest == None or cchDest < 1:
        return E_INVALIDARG

    lstrcpy( strDest, TEXT("") )

    # Open the appropriate registry key
    hKey: "HKEY" = None
    lResult = RegOpenKeyEx( HKEY_LOCAL_MACHINE, _T("Software\\Microsoft\\DirectX SDK"), 0, KEY_READ, hKey )
    if ERROR_SUCCESS != lResult:
        return E_FAIL

    dwType: "DWORD" = None
    dwSize = cchDest * len(TCHAR)
    lResult = RegQueryValueEx( hKey, _T("DX9SDK Samples Path"), None, dwType, strDest, dwSize )
    strDest[cchDest-1] = 0  # RegQueryValueEx doesn't NULL term if buffer too small
    RegCloseKey( hKey )

    if ERROR_SUCCESS != lResult:
        return E_FAIL

    strMedia = _T("\\Media\\")
    if lstrlen(strDest) + lstrlen(strMedia) < cchDest:
        _tcscat( strDest, strMedia )
    else:
        return E_INVALIDARG

    return S_OK
# #endif // !UNDER_CE



# #ifndef UNDER_CE
#-----------------------------------------------------------------------------
# Name: DXUtil_FindMediaFileCch()
# Desc: Returns a valid path to a DXSDK media file
#       cchDest is the size in TCHARs of strDestPath.  Be careful not to
#       pass in sizeof(strDest) on UNICODE builds.
#-----------------------------------------------------------------------------
def DXUtil_FindMediaFileCch(strDestPath, cchDest, strFilename) -> "HRESULT":
    hr: "HRESULT" = None
    file: "HANDLE" = None
    strShortNameTmp = None
    strShortName = [None] * MAX_PATH  # was TCHAR[MAX_PATH]
    cchPath: "int" = None

    if None==strFilename or None==strDestPath or cchDest < 1:
        return E_INVALIDARG

    lstrcpy( strDestPath, TEXT("") )
    lstrcpy( strShortName, TEXT("") )

    # Build full path name from strFileName (strShortName will be just the leaf filename)
    cchPath = GetFullPathName(strFilename, cchDest, strDestPath, strShortNameTmp)
    if (cchPath == 0) or (cchDest <= cchPath):
        return E_FAIL
    if strShortNameTmp:
        lstrcpyn( strShortName, strShortNameTmp, MAX_PATH )

    # first try to find the filename given a full path
    file = CreateFile( strDestPath, GENERIC_READ, FILE_SHARE_READ, None, OPEN_EXISTING, 0, None )
    if INVALID_HANDLE_VALUE != file:
        CloseHandle( file )
        return S_OK

    # next try to find the filename in the current working directory (path stripped)
    file = CreateFile( strShortName, GENERIC_READ, FILE_SHARE_READ, None, OPEN_EXISTING, 0, None )
    if INVALID_HANDLE_VALUE != file:
        _tcsncpy( strDestPath, strShortName, cchDest )
        strDestPath[cchDest-1] = 0  # _tcsncpy doesn't NULL term if it runs out of space
        CloseHandle( file )
        return S_OK

    # last, check if the file exists in the media directory
    if FAILED( hr = DXUtil_GetDXSDKMediaPathCch( strDestPath, cchDest ) ):
        return hr

    if lstrlen(strDestPath) + lstrlen(strShortName) < cchDest:
        lstrcat( strDestPath, strShortName )
    else:
        return E_INVALIDARG

    file = CreateFile( strDestPath, GENERIC_READ, FILE_SHARE_READ, None, OPEN_EXISTING, 0, None )
    if INVALID_HANDLE_VALUE != file:
        CloseHandle( file )
        return S_OK

    # On failure, just return the file as the path
    _tcsncpy( strDestPath, strFilename, cchDest )
    strDestPath[cchDest-1] = 0  # _tcsncpy doesn't NULL term if it runs out of space
    return HRESULT_FROM_WIN32( ERROR_FILE_NOT_FOUND )
# #endif // !UNDER_CE




#-----------------------------------------------------------------------------
# Name: DXUtil_ReadStringRegKeyCch()
# Desc: Helper function to read a registry key string
#       cchDest is the size in TCHARs of strDest.  Be careful not to
#       pass in sizeof(strDest) on UNICODE builds.
#-----------------------------------------------------------------------------
def DXUtil_ReadStringRegKeyCch(hKey, strRegName, strDest, cchDest, strDefault) -> "HRESULT":
    dwType: "DWORD" = None
    cbDest = cchDest * len(TCHAR)

    if ERROR_SUCCESS != RegQueryValueEx( hKey, strRegName, 0, dwType, strDest, cbDest ):
        _tcsncpy( strDest, strDefault, cchDest )
        strDest[cchDest-1] = 0

        if dwType != REG_SZ:
            return E_FAIL

        return S_OK

    return E_FAIL




#-----------------------------------------------------------------------------
# Name: DXUtil_WriteStringRegKey()
# Desc: Helper function to write a registry key string
#-----------------------------------------------------------------------------
def DXUtil_WriteStringRegKey(hKey, strRegName, strValue) -> "HRESULT":
    if None == strValue:
        return E_INVALIDARG

    cbValue = (_tcslen(strValue)+1) * len(TCHAR)

    if ERROR_SUCCESS != RegSetValueEx( hKey, strRegName, 0, REG_SZ, strValue, cbValue ):
        return E_FAIL

    return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_ReadIntRegKey()
# Desc: Helper function to read a registry key int
#-----------------------------------------------------------------------------
def DXUtil_ReadIntRegKey(hKey, strRegName, pdwDest, dwDefault) -> "HRESULT":
    dwType: "DWORD" = None
    dwLength = len(DWORD)

    if ERROR_SUCCESS != RegQueryValueEx( hKey, strRegName, 0, dwType, pdwDest, dwLength ):
        *pdwDest = dwDefault
        if dwType != REG_DWORD:
            return E_FAIL

        return S_OK

    return E_FAIL




#-----------------------------------------------------------------------------
# Name: DXUtil_WriteIntRegKey()
# Desc: Helper function to write a registry key int
#-----------------------------------------------------------------------------
def DXUtil_WriteIntRegKey(hKey, strRegName, dwValue) -> "HRESULT":
    if ERROR_SUCCESS != RegSetValueEx( hKey, strRegName, 0, REG_DWORD, (BYTE*)&dwValue, len(DWORD) ):
        return E_FAIL

    return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_ReadBoolRegKey()
# Desc: Helper function to read a registry key BOOL
#-----------------------------------------------------------------------------
def DXUtil_ReadBoolRegKey(hKey, strRegName, pbDest, bDefault) -> "HRESULT":
    dwType: "DWORD" = None
    dwLength = len(BOOL)

    if ERROR_SUCCESS != RegQueryValueEx( hKey, strRegName, 0, dwType, pbDest, dwLength ):
        *pbDest = bDefault
        if dwType != REG_DWORD:
            return E_FAIL

        return S_OK

    return E_FAIL




#-----------------------------------------------------------------------------
# Name: DXUtil_WriteBoolRegKey()
# Desc: Helper function to write a registry key BOOL
#-----------------------------------------------------------------------------
def DXUtil_WriteBoolRegKey(hKey, strRegName, bValue) -> "HRESULT":
    if ERROR_SUCCESS != RegSetValueEx( hKey, strRegName, 0, REG_DWORD, (BYTE*)&bValue, len(BOOL) ):
        return E_FAIL

    return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_ReadGuidRegKey()
# Desc: Helper function to read a registry key guid
#-----------------------------------------------------------------------------
def DXUtil_ReadGuidRegKey(hKey, strRegName, pGuidDest, guidDefault) -> "HRESULT":
    dwType: "DWORD" = None
    dwLength = len(GUID)

    if ERROR_SUCCESS != RegQueryValueEx( hKey, strRegName, 0, dwType, pGuidDest, dwLength ):
        *pGuidDest = guidDefault
        if dwType != REG_BINARY:
            return E_FAIL

        return S_OK

    return E_FAIL




#-----------------------------------------------------------------------------
# Name: DXUtil_WriteGuidRegKey()
# Desc: Helper function to write a registry key guid
#-----------------------------------------------------------------------------
def DXUtil_WriteGuidRegKey(hKey, strRegName, guidValue) -> "HRESULT":
    if ERROR_SUCCESS != RegSetValueEx( hKey, strRegName, 0, REG_BINARY, (BYTE*)&guidValue, len(GUID) ):
        return E_FAIL

    return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_Timer()
# Desc: Performs timer opertations. Use the following commands:
#          TIMER_RESET           - to reset the timer
#          TIMER_START           - to start the timer
#          TIMER_STOP            - to stop (or pause) the timer
#          TIMER_ADVANCE         - to advance the timer by 0.1 seconds
#          TIMER_GETABSOLUTETIME - to get the absolute system time
#          TIMER_GETAPPTIME      - to get the current time
#          TIMER_GETELAPSEDTIME  - to get the time that elapsed between
#                                  TIMER_GETELAPSEDTIME calls
#-----------------------------------------------------------------------------
def DXUtil_Timer(command) -> "FLOAT __stdcall":
    m_bTimerInitialized = False
    m_bUsingQPF = False
    m_bTimerStopped = True
    m_llQPFTicksPerSec = 0

    # Initialize the timer
    if False == m_bTimerInitialized:
        m_bTimerInitialized = True

        # Use QueryPerformanceFrequency() to get frequency of timer.  If QPF is
        # not supported, we will timeGetTime() which returns milliseconds.
        qwTicksPerSec: "LARGE_INTEGER" = None
        m_bUsingQPF = QueryPerformanceFrequency( qwTicksPerSec )
        if m_bUsingQPF:
            m_llQPFTicksPerSec = qwTicksPerSec.QuadPart

    if m_bUsingQPF:
        m_llStopTime = 0
        m_llLastElapsedTime = 0
        m_llBaseTime = 0
        fTime: "double" = None
        fElapsedTime: "double" = None
        qwTime: "LARGE_INTEGER" = None

        # Get either the current time or the stop time, depending
        # on whether we're stopped and what command was sent
        if m_llStopTime != 0 and command != TIMER_START and command != TIMER_GETABSOLUTETIME:
            qwTime.QuadPart = m_llStopTime
        else:
            QueryPerformanceCounter( qwTime )

        # Return the elapsed time
        if command == TIMER_GETELAPSEDTIME:
            fElapsedTime = ( qwTime.QuadPart - m_llLastElapsedTime ) / m_llQPFTicksPerSec
            m_llLastElapsedTime = qwTime.QuadPart
            return fElapsedTime

        # Return the current time
        if command == TIMER_GETAPPTIME:
            fAppTime = ( qwTime.QuadPart - m_llBaseTime ) / m_llQPFTicksPerSec
            return fAppTime

        # Reset the timer
        if command == TIMER_RESET:
            m_llBaseTime = qwTime.QuadPart
            m_llLastElapsedTime = qwTime.QuadPart
            m_llStopTime = 0
            m_bTimerStopped = False
            return 0.0

        # Start the timer
        if command == TIMER_START:
            if m_bTimerStopped:
                m_llBaseTime += qwTime.QuadPart - m_llStopTime
            m_llStopTime = 0
            m_llLastElapsedTime = qwTime.QuadPart
            m_bTimerStopped = False
            return 0.0

        # Stop the timer
        if command == TIMER_STOP:
            if not m_bTimerStopped:
                m_llStopTime = qwTime.QuadPart
                m_llLastElapsedTime = qwTime.QuadPart
                m_bTimerStopped = True
            return 0.0

        # Advance the timer by 1/10th second
        if command == TIMER_ADVANCE:
            m_llStopTime += m_llQPFTicksPerSec/10
            return 0.0

        if command == TIMER_GETABSOLUTETIME:
            fTime = qwTime.QuadPart / m_llQPFTicksPerSec
            return fTime

        return -1.0  # Invalid command specified
    else:
        # Get the time using timeGetTime()
        m_fLastElapsedTime = 0.0
        m_fBaseTime = 0.0
        m_fStopTime = 0.0
        fTime: "double" = None
        fElapsedTime: "double" = None

        # Get either the current time or the stop time, depending
        # on whether we're stopped and what command was sent
        if m_fStopTime != 0.0 and command != TIMER_START and command != TIMER_GETABSOLUTETIME:
            fTime = m_fStopTime
        else:
            fTime = GETTIMESTAMP() * 0.001

        # Return the elapsed time
        if command == TIMER_GETELAPSEDTIME:
            fElapsedTime = (fTime - m_fLastElapsedTime)
            m_fLastElapsedTime = fTime
            return fElapsedTime

        # Return the current time
        if command == TIMER_GETAPPTIME:
            return (fTime - m_fBaseTime)

        # Reset the timer
        if command == TIMER_RESET:
            m_fBaseTime = fTime
            m_fLastElapsedTime = fTime
            m_fStopTime = 0
            m_bTimerStopped = False
            return 0.0

        # Start the timer
        if command == TIMER_START:
            if m_bTimerStopped:
                m_fBaseTime += fTime - m_fStopTime
            m_fStopTime = 0.0
            m_fLastElapsedTime = fTime
            m_bTimerStopped = False
            return 0.0

        # Stop the timer
        if command == TIMER_STOP:
            if not m_bTimerStopped:
                m_fStopTime = fTime
                m_fLastElapsedTime = fTime
                m_bTimerStopped = True
            return 0.0

        # Advance the timer by 1/10th second
        if command == TIMER_ADVANCE:
            m_fStopTime += 0.1
            return 0.0

        if command == TIMER_GETABSOLUTETIME:
            return fTime

        return -1.0  # Invalid command specified




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertAnsiStringToWideCch()
# Desc: This is a UNICODE conversion utility to convert a CHAR string into a
#       WCHAR string.
#       cchDestChar is the size in TCHARs of wstrDestination.  Be careful not to
#       pass in sizeof(strDest)
#-----------------------------------------------------------------------------
def DXUtil_ConvertAnsiStringToWideCch(wstrDestination, strSource, cchDestChar) -> "HRESULT":
    if wstrDestination==None or strSource==None or cchDestChar < 1:
        return E_INVALIDARG

    nResult = MultiByteToWideChar( CP_ACP, 0, strSource, -1, wstrDestination, cchDestChar )
    wstrDestination[cchDestChar-1] = 0

    if nResult == 0:
        return E_FAIL
    return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertWideStringToAnsi()
# Desc: This is a UNICODE conversion utility to convert a WCHAR string into a
#       CHAR string.
#       cchDestChar is the size in TCHARs of strDestination
#-----------------------------------------------------------------------------
def DXUtil_ConvertWideStringToAnsiCch(strDestination, wstrSource, cchDestChar) -> "HRESULT":
    if strDestination==None or wstrSource==None or cchDestChar < 1:
        return E_INVALIDARG

    nResult = WideCharToMultiByte( CP_ACP, 0, wstrSource, -1, strDestination, cchDestChar*len(CHAR), None, None )
    strDestination[cchDestChar-1] = 0

    if nResult == 0:
        return E_FAIL
    return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertGenericStringToAnsi()
# Desc: This is a UNICODE conversion utility to convert a TCHAR string into a
#       CHAR string.
#       cchDestChar is the size in TCHARs of strDestination
#-----------------------------------------------------------------------------
def DXUtil_ConvertGenericStringToAnsiCch(strDestination, tstrSource, cchDestChar) -> "HRESULT":
    if strDestination==None or tstrSource==None or cchDestChar < 1:
        return E_INVALIDARG

    # #ifdef _UNICODE
    return DXUtil_ConvertWideStringToAnsiCch( strDestination, tstrSource, cchDestChar )
    # #else
    strncpy( strDestination, tstrSource, cchDestChar )
    strDestination[cchDestChar-1] = '\0'
    return S_OK
    # #endif




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertGenericStringToWide()
# Desc: This is a UNICODE conversion utility to convert a TCHAR string into a
#       WCHAR string.
#       cchDestChar is the size in TCHARs of wstrDestination.  Be careful not to
#       pass in sizeof(strDest)
#-----------------------------------------------------------------------------
def DXUtil_ConvertGenericStringToWideCch(wstrDestination, tstrSource, cchDestChar) -> "HRESULT":
    if wstrDestination==None or tstrSource==None or cchDestChar < 1:
        return E_INVALIDARG

    # #ifdef _UNICODE
    wcsncpy( wstrDestination, tstrSource, cchDestChar )
    wstrDestination[cchDestChar-1] = L'\0'
    return S_OK
    # #else
    return DXUtil_ConvertAnsiStringToWideCch( wstrDestination, tstrSource, cchDestChar )
    # #endif




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertAnsiStringToGeneric()
# Desc: This is a UNICODE conversion utility to convert a CHAR string into a
#       TCHAR string.
#       cchDestChar is the size in TCHARs of tstrDestination.  Be careful not to
#       pass in sizeof(strDest) on UNICODE builds
#-----------------------------------------------------------------------------
def DXUtil_ConvertAnsiStringToGenericCch(tstrDestination, strSource, cchDestChar) -> "HRESULT":
    if tstrDestination==None or strSource==None or cchDestChar < 1:
        return E_INVALIDARG

    # #ifdef _UNICODE
    return DXUtil_ConvertAnsiStringToWideCch( tstrDestination, strSource, cchDestChar )
    # #else
    strncpy( tstrDestination, strSource, cchDestChar )
    tstrDestination[cchDestChar-1] = '\0'
    return S_OK
    # #endif




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertAnsiStringToGeneric()
# Desc: This is a UNICODE conversion utility to convert a WCHAR string into a
#       TCHAR string.
#       cchDestChar is the size in TCHARs of tstrDestination.  Be careful not to
#       pass in sizeof(strDest) on UNICODE builds
#-----------------------------------------------------------------------------
def DXUtil_ConvertWideStringToGenericCch(tstrDestination, wstrSource, cchDestChar) -> "HRESULT":
    if tstrDestination==None or wstrSource==None or cchDestChar < 1:
        return E_INVALIDARG

    # #ifdef _UNICODE
    wcsncpy( tstrDestination, wstrSource, cchDestChar )
    tstrDestination[cchDestChar-1] = L'\0'
    return S_OK
    # #else
    return DXUtil_ConvertWideStringToAnsiCch( tstrDestination, wstrSource, cchDestChar )
    # #endif





#-----------------------------------------------------------------------------
# Name: DXUtil_LaunchReadme()
# Desc: Finds and opens the readme.txt for this sample
#-----------------------------------------------------------------------------
def DXUtil_LaunchReadme(hWnd, strLoc) -> "VOID":

    # #ifdef UNDER_CE
    # This is not available on PocketPC
    MessageBox( hWnd, TEXT("For operating instructions, please open the ") TEXT("readme.txt file included with the project."), TEXT("DirectX SDK Sample"), MB_ICONWARNING | MB_OK )

    return
    # #else

    bSuccess = False
    bFound = False
    strReadmePath = [None] * 1024  # was TCHAR[1024]
    strExeName = [None] * MAX_PATH  # was TCHAR[MAX_PATH]
    strExePath = [None] * MAX_PATH  # was TCHAR[MAX_PATH]
    strSamplePath = [None] * MAX_PATH  # was TCHAR[MAX_PATH]
    strLastSlash = None

    lstrcpy( strReadmePath, TEXT("") )
    lstrcpy( strExePath, TEXT("") )
    lstrcpy( strExeName, TEXT("") )
    lstrcpy( strSamplePath, TEXT("") )

    # If the user provided a location for the readme, check there first.
    if strLoc:
        hKey: "HKEY" = None
        lResult = RegOpenKeyEx( HKEY_LOCAL_MACHINE, _T("Software\\Microsoft\\DirectX SDK"), 0, KEY_READ, hKey )
        if ERROR_SUCCESS == lResult:
            dwType: "DWORD" = None
            dwSize = MAX_PATH * len(TCHAR)
            lResult = RegQueryValueEx( hKey, _T("DX9SDK Samples Path"), None, dwType, strSamplePath, dwSize )
            strSamplePath[MAX_PATH-1] = 0  # RegQueryValueEx doesn't NULL term if buffer too small

            if ERROR_SUCCESS == lResult:
                _sntprintf( strReadmePath, 1023, TEXT("%s\\C++\\%s\\readme.txt"), strSamplePath, strLoc )
                strReadmePath[1023] = 0

                if GetFileAttributes( strReadmePath ) != 0xFFFFFFFF:
                    bFound = True

        RegCloseKey( hKey )

    # Get the exe name, and exe path
    GetModuleFileName( None, strExePath, MAX_PATH )
    strExePath[MAX_PATH-1]=0

    strLastSlash = _tcsrchr( strExePath, TEXT('\\') )
    if strLastSlash:
        _tcsncpy( strExeName, strLastSlash[1], MAX_PATH )
        strExeName[MAX_PATH-1]=0

        # Chop the exe name from the exe path
        *strLastSlash = 0

        # Chop the .exe from the exe name
        strLastSlash = _tcsrchr( strExeName, TEXT('.') )
        if strLastSlash:
            *strLastSlash = 0

    if not bFound:
        # Search in "%EXE_DIR%\..\%EXE_NAME%".  This matchs the DirectX SDK layout
        _tcscpy( strReadmePath, strExePath )

        strLastSlash = _tcsrchr( strReadmePath, TEXT('\\') )
        if strLastSlash:
            *strLastSlash = 0
        lstrcat( strReadmePath, TEXT("\\") )
        lstrcat( strReadmePath, strExeName )
        lstrcat( strReadmePath, TEXT("\\readme.txt") )
        if GetFileAttributes( strReadmePath ) != 0xFFFFFFFF:
            bFound = True

    if not bFound:
        # Search in "%EXE_DIR%\"
        _tcscpy( strReadmePath, strExePath )
        lstrcat( strReadmePath, TEXT("\\readme.txt") )
        if GetFileAttributes( strReadmePath ) != 0xFFFFFFFF:
            bFound = True

    if not bFound:
        # Search in "%EXE_DIR%\.."
        _tcscpy( strReadmePath, strExePath )
        strLastSlash = _tcsrchr( strReadmePath, TEXT('\\') )
        if strLastSlash:
            *strLastSlash = 0
        lstrcat( strReadmePath, TEXT("\\readme.txt") )
        if GetFileAttributes( strReadmePath ) != 0xFFFFFFFF:
            bFound = True

    if not bFound:
        # Search in "%EXE_DIR%\..\.."
        _tcscpy( strReadmePath, strExePath )
        strLastSlash = _tcsrchr( strReadmePath, TEXT('\\') )
        if strLastSlash:
            *strLastSlash = 0
        strLastSlash = _tcsrchr( strReadmePath, TEXT('\\') )
        if strLastSlash:
            *strLastSlash = 0
        lstrcat( strReadmePath, TEXT("\\readme.txt") )
        if GetFileAttributes( strReadmePath ) != 0xFFFFFFFF:
            bFound = True

    if bFound:
        # GetProcAddress for ShellExecute, so we don't have to include shell32.lib
        # in every project that uses dxutil.cpp
        pShellExecute = None
        hInstShell32 = LoadLibrary(TEXT("shell32.dll"))
        if hInstShell32 != None:
            # #ifdef UNICODE
            pShellExecute = GetProcAddress(hInstShell32, _TWINCE("ShellExecuteW"))
            # #else
            pShellExecute = GetProcAddress(hInstShell32, _TWINCE("ShellExecuteA"))
            # #endif
            if pShellExecute != None:
                if pShellExecute( hWnd, TEXT("open"), strReadmePath, None, None, SW_SHOW ) > (HINSTANCE) 32:
                    bSuccess = True

            FreeLibrary(hInstShell32)

    if not bSuccess:
        # Tell the user that the readme couldn't be opened
        MessageBox( hWnd, TEXT("Could not find readme.txt"), TEXT("DirectX SDK Sample"), MB_ICONWARNING | MB_OK )

    # #endif // UNDER_CE





#-----------------------------------------------------------------------------
# Name: DXUtil_Trace()
# Desc: Outputs to the debug stream a formatted string with a variable-
#       argument list.
#-----------------------------------------------------------------------------
#VOID DXUtil_Trace( TCHAR* strMsg, ... )
#{
##if defined(DEBUG) | defined(_DEBUG)
#    TCHAR strBuffer[512];
#
#    va_list args;
#    va_start(args, strMsg);
#    _vsntprintf( strBuffer, 512, strMsg, args );
#    va_end(args);
#
#    OutputDebugString( strBuffer );
##else
#    UNREFERENCED_PARAMETER(strMsg);
##endif
#}




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertStringToGUID()
# Desc: Converts a string to a GUID
#-----------------------------------------------------------------------------
def DXUtil_ConvertStringToGUID(strSrc, pGuidDest) -> "HRESULT":
    aiTmp = [None] * 10  # was UINT[10]

    if( _stscanf( strSrc, TEXT("
        ZeroMemory( pGuidDest, len(GUID) )
        return E_FAIL
    else:
        pGuidDest.Data2 = aiTmp[0]
        pGuidDest.Data3 = aiTmp[1]
        pGuidDest.Data4[0] = aiTmp[2]
        pGuidDest.Data4[1] = aiTmp[3]
        pGuidDest.Data4[2] = aiTmp[4]
        pGuidDest.Data4[3] = aiTmp[5]
        pGuidDest.Data4[4] = aiTmp[6]
        pGuidDest.Data4[5] = aiTmp[7]
        pGuidDest.Data4[6] = aiTmp[8]
        pGuidDest.Data4[7] = aiTmp[9]
        return S_OK




#-----------------------------------------------------------------------------
# Name: DXUtil_ConvertGUIDToStringCch()
# Desc: Converts a GUID to a string
#       cchDestChar is the size in TCHARs of strDest.  Be careful not to
#       pass in sizeof(strDest) on UNICODE builds
#-----------------------------------------------------------------------------
def DXUtil_ConvertGUIDToStringCch(pGuidSrc, strDest, cchDestChar) -> "HRESULT":
    nResult = _sntprintf( strDest, cchDestChar, TEXT("

    if nResult < 0:
        return E_FAIL
    return S_OK




#-----------------------------------------------------------------------------
# Name: CArrayList constructor
# Desc:
#-----------------------------------------------------------------------------
def __init__(self, Type, BytesPerEntry):
    if Type == AL_REFERENCE:
        BytesPerEntry = len(void*)
    m_ArrayListType = Type
    m_pData = None
    m_BytesPerEntry = BytesPerEntry
    m_NumEntries = 0
    m_NumEntriesAllocated = 0



#-----------------------------------------------------------------------------
# Name: CArrayList destructor
# Desc:
#-----------------------------------------------------------------------------
def __del__(self):
    if m_pData != None:
        del m_pData




#-----------------------------------------------------------------------------
# Name: CArrayList::Add
# Desc: Adds pEntry to the list.
#-----------------------------------------------------------------------------
def Add(self, pEntry) -> "HRESULT":
    if m_BytesPerEntry == 0:
        return E_FAIL
    if m_pData == None or m_NumEntries + 1 > m_NumEntriesAllocated:
        pDataNew: "void" = None
        NumEntriesAllocatedNew: "UINT" = None
        if m_NumEntriesAllocated == 0:
            NumEntriesAllocatedNew = 16
        else:
            NumEntriesAllocatedNew = m_NumEntriesAllocated * 2
        pDataNew = BYTE[NumEntriesAllocatedNew * m_BytesPerEntry]
        if pDataNew == None:
            return E_OUTOFMEMORY
        if m_pData != None:
            CopyMemory( pDataNew, m_pData, m_NumEntries * m_BytesPerEntry )
            del m_pData
        m_pData = pDataNew
        m_NumEntriesAllocated = NumEntriesAllocatedNew

    if m_ArrayListType == AL_VALUE:
        CopyMemory( m_pData + (m_NumEntries * m_BytesPerEntry), pEntry, m_BytesPerEntry )
    else:
        *((m_pData) + m_NumEntries) = pEntry
    m_NumEntries += 1

    return S_OK




#-----------------------------------------------------------------------------
# Name: CArrayList::Remove
# Desc: Remove the item at Entry in the list, and collapse the array.
#-----------------------------------------------------------------------------
def Remove(self, Entry) -> None:
    # Decrement count
    m_NumEntries -= 1

    # Find the entry address
    pData = m_pData + (Entry * m_BytesPerEntry)

    # Collapse the array
    MoveMemory( pData, pData + m_BytesPerEntry, ( m_NumEntries - Entry ) * m_BytesPerEntry )




#-----------------------------------------------------------------------------
# Name: CArrayList::GetPtr
# Desc: Returns a pointer to the Entry'th entry in the list.
#-----------------------------------------------------------------------------
def GetPtr(self, Entry) -> None:
    if m_ArrayListType == AL_VALUE:
        return m_pData + (Entry * m_BytesPerEntry)
    else:
        return *((m_pData) + Entry)




#-----------------------------------------------------------------------------
# Name: CArrayList::Contains
# Desc: Returns whether the list contains an entry identical to the
#       specified entry data.
#-----------------------------------------------------------------------------
def Contains(self, pEntryData) -> "bool":
    for iEntry in range(0, m_NumEntries):
        if m_ArrayListType == AL_VALUE:
            if memcmp( GetPtr(iEntry), pEntryData, m_BytesPerEntry ) == 0:
                return True
        else:
            if GetPtr(iEntry) == pEntryData:
                return True
    return False




#-----------------------------------------------------------------------------
# Name: BYTE helper functions
# Desc: cchDestChar is the size in BYTEs of strDest.  Be careful not to
#       pass use sizeof() if the strDest is a string pointer.
#       eg.
#       TCHAR* sz = new TCHAR[100]; // sizeof(sz)  == 4
#       TCHAR sz2[100];             // sizeof(sz2) == 200
#-----------------------------------------------------------------------------
def DXUtil_ConvertAnsiStringToWideCb(wstrDestination, strSource, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertAnsiStringToWideCch( wstrDestination, strSource, cbDestChar / len(WCHAR) )

def DXUtil_ConvertWideStringToAnsiCb(strDestination, wstrSource, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertWideStringToAnsiCch( strDestination, wstrSource, cbDestChar / len(CHAR) )

def DXUtil_ConvertGenericStringToAnsiCb(strDestination, tstrSource, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertGenericStringToAnsiCch( strDestination, tstrSource, cbDestChar / len(CHAR) )

def DXUtil_ConvertGenericStringToWideCb(wstrDestination, tstrSource, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertGenericStringToWideCch( wstrDestination, tstrSource, cbDestChar / len(WCHAR) )

def DXUtil_ConvertAnsiStringToGenericCb(tstrDestination, strSource, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertAnsiStringToGenericCch( tstrDestination, strSource, cbDestChar / len(TCHAR) )

def DXUtil_ConvertWideStringToGenericCb(tstrDestination, wstrSource, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertWideStringToGenericCch( tstrDestination, wstrSource, cbDestChar / len(TCHAR) )

def DXUtil_ReadStringRegKeyCb(hKey, strRegName, strDest, cbDest, strDefault) -> "HRESULT":
    return DXUtil_ReadStringRegKeyCch( hKey, strRegName, strDest, cbDest / len(TCHAR), strDefault )

def DXUtil_ConvertGUIDToStringCb(pGuidSrc, strDest, cbDestChar) -> "HRESULT":
    return DXUtil_ConvertGUIDToStringCch( pGuidSrc, strDest, cbDestChar / len(TCHAR) )

# #ifndef UNDER_CE
def DXUtil_GetDXSDKMediaPathCb(szDest, cbDest) -> "HRESULT":
    return DXUtil_GetDXSDKMediaPathCch( szDest, cbDest / len(TCHAR) )

def DXUtil_FindMediaFileCb(szDestPath, cbDest, strFilename) -> "HRESULT":
    return DXUtil_FindMediaFileCch( szDestPath, cbDest / len(TCHAR), strFilename )
# #endif // !UNDER_CE
