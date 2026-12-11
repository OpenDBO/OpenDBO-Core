# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCommand.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCommand.cpp` (529 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCommand.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CFixedString import *  # noqa: F403 (it is fine)
from CFixedStringList import *  # noqa: F403 (it is fine)
from CSerializer import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CEntityCommand import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwBool CEntityCommand.m_bInParsing = False
RwBool CEntityCommand.m_bInWaiting = False
RwBool CEntityCommand.m_bInExecuting = False


#-----------------------------------------------------------------------------
# Name			: Parse
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Parse(self, pCommandStringSrc, eCategory) -> "RwBool":
    Assert( pCommandStringSrc != None )

    #pCommandString = _tcslwr( _tcsdup( pCommandString ) );
    pCommandString = NTL_NEW RwChar[rwstrlen( pCommandStringSrc ) + 1]
    memcpy( pCommandString, pCommandStringSrc, rwstrlen( pCommandStringSrc ) )
    pCommandString[rwstrlen( pCommandStringSrc )] = '\0'

    pSerializer = NTL_NEW( CSerializer )
    Assert( pSerializer != None )

    bResult: "RwBool" = None

    bResult = pSerializer.LoadFromString( pCommandString )
    if bResult == False:
        Assert( not "LoadFromString() Fail" )

        NTL_DELETE( pSerializer )
        NTL_ARRAY_DELETE( pCommandString )

        return False

    iIndex = 0

    bResult = Parse( pSerializer, iIndex, eCategory )
    if bResult == False:
        Assert( not "Parse() Fail" )

    NTL_DELETE( pSerializer )
    NTL_ARRAY_DELETE( pCommandString )

    return bResult


#-----------------------------------------------------------------------------
# Name			: Parse
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Parse(self, pSerializer, riPosition, eCategory) -> "RwBool":
    if m_bInParsing != False or m_bInWaiting != False:  #|| m_bInExecuting != FALSE )
        Assert( not "Locked Command" )

        return False

    m_bInParsing = True

    m_eCategory = eCategory

    pWord = None
    bHeaderFound = False

    while pSerializer.GetSize() > riPosition:
        pWord = pSerializer.GetWord( riPosition )

        if pWord != None and pWord.IsString() != False and (pWord.GetString())[0] == '#':
            bHeaderFound = True

            break

        riPosition += 1

    if pWord == None or bHeaderFound == False:
        m_bInParsing = False

        m_eType = ENTITY_COMMAND_TYPE_ETCS

        #		Assert( !"Header was not Found" );

        return False

    if _tcscmp( pWord.GetString(), RWSTRING( "#create" ) ) == 0:
        if ParseCreate( pSerializer, riPosition += 1 ) == False:
            m_bInParsing = False

            Assert( not "ParseCreate() Fail" )

            return False
    elif _tcscmp( pWord.GetString(), RWSTRING( "#destroy" ) ) == 0:
        if ParseDestroy( pSerializer, riPosition += 1 ) == False:
            m_bInParsing = False

            Assert( not "ParseDestroy() Fail" )

            return False
    elif _tcscmp( pWord.GetString(), RWSTRING( "#move" ) ) == 0:
        if ParseMove( pSerializer, riPosition += 1 ) == False:
            m_bInParsing = False

            Assert( not "ParseMove() Fail" )

            return False
    elif _tcscmp( pWord.GetString(), RWSTRING( "#rotate" ) ) == 0:
        if ParseRotate( pSerializer, riPosition += 1 ) == False:
            m_bInParsing = False

            Assert( not "ParseRotate() Fail" )

            return False
    elif _tcscmp( pWord.GetString(), RWSTRING( "#scale" ) ) == 0:
        if ParseScale( pSerializer, riPosition += 1 ) == False:
            m_bInParsing = False

            Assert( not "ParseScale() Fail" )

            return False
    elif _tcscmp( pWord.GetString(), RWSTRING( "#sector" ) ) == 0:
        if ParseSector( pSerializer, riPosition += 1 ) == False:
            m_bInParsing = False

            Assert( not "ParseSector() Fail" )

            return False
    else:
        #g_Log( const_cast<RwChar *>(pWord->GetString()) );

        Assert( not "Undefinded Command" )

        m_bInParsing = False

        return False

    m_bInParsing = False
    m_bInWaiting = True

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_pExtData != None:
        NTL_DELETE( m_pExtData )
        m_pExtData = None

    if m_pPriData != None:
        NTL_DELETE( m_pPriData )
        m_pPriData = None

    return


#-----------------------------------------------------------------------------
# Name			: Execute
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Execute(self, pResultString) -> "RwBool":
    if m_bInWaiting != False:
        m_bInWaiting = False

    if m_bInParsing != False or m_bInWaiting != False:  #|| m_bInExecuting != FALSE )
        Assert( not "Locked Command" )

        return False

    m_bInExecuting = True

    bResult: "RwBool" = None

    match m_eType:
        case ENTITY_COMMAND_TYPE_CREATE:
            bResult = ExecuteCommandCreate( pResultString )

            break

        case ENTITY_COMMAND_TYPE_DESTROY:
            bResult = ExecuteCommandDestroy( pResultString )

            break

        case ENTITY_COMMAND_TYPE_MOVE:
            bResult = ExecuteCommandMove( pResultString )

            break

        case ENTITY_COMMAND_TYPE_ROTATE:
            bResult = ExecuteCommandRotate( pResultString )

            break

        case ENTITY_COMMAND_TYPE_SCALE:
            bResult = ExecuteCommandScale( pResultString )

            break

        case ENTITY_COMMAND_TYPE_ETCS:
            bResult = True

            break

        case _:
            Assert( not "Undefined Command Type" )

            bResult = False

    m_bInExecuting = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_eType = ENTITY_COMMAND_TYPE_NONE
    m_eCategory = ENTITY_COMMAND_CATEGORY_NONE
    m_pPriData = None
    m_pExtData = None
    m_pResultData = None

    return


#-----------------------------------------------------------------------------
# Name			: ParseFromFile
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseFromFile(self, pFilePath) -> "RwBool":
    hFile: "HANDLE" = None

    Assert( pFilePath != None )

    hFile = CreateFileSafe( pFilePath, True )

    if hFile == INVALID_HANDLE_VALUE:
        Assert( not "CreateFile() Failure" )

        return False

    lptTextBuffer: "TCHAR" = None
    iFileSize: "RwInt32" = None
    dwReadSize: "DWORD" = None

    iFileSize = GetFileSize( hFile, None )
    if iFileSize == 0:
        return False

    lptTextBuffer = NTL_NEW char[iFileSize + len( RwChar )]
    if lptTextBuffer == None:
        return False

    ZeroMemory( lptTextBuffer, iFileSize + len( RwChar ) )
    if ReadFile( hFile, lptTextBuffer, iFileSize, dwReadSize, None ) == False:
        del lptTextBuffer

        return False

    CloseHandle( hFile )

    iPosition = 0

    while lptTextBuffer[iPosition] != '\0':
        iBeginPosition = iPosition

        while lptTextBuffer[iPosition] != '\n':
            iPosition += 1

        Char = '\0'
        Swap( lptTextBuffer[iPosition + 1], Char )

        pCommand = NTL_NEW( CEntityCommand )
        Assert( pCommand != None )

        if pCommand.Parse( lptTextBuffer[iBeginPosition] ) != False:
            if pCommand.Execute() != False:
                pass  # TODO(snake): port the rest of this
                #g_Log( &(lptTextBuffer[iBeginPosition]) );
            else:
                Assert( not "Command->Execute() Fail" )
        else:
            Assert( not "Command->Parse() Fail" )

        NTL_DELETE( pCommand )

        Swap( lptTextBuffer[iPosition + 1], Char )

        iPosition += 1

    NTL_ARRAY_DELETE( lptTextBuffer )

    return True


#-----------------------------------------------------------------------------
# Name			: CreateCommand
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateCommand(self) -> "CEntityCommand":
    return NTL_NEW( CEntityCommand )


#-----------------------------------------------------------------------------
# Name			: CreateCommand
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateCommand(self, pCommandString, eCategory) -> "CEntityCommand":
    pNewCommand = CEntityCommand.CreateCommand()

    if pNewCommand.Parse( pCommandString, eCategory ) == False:
        NTL_DELETE( pNewCommand )

        return None

    return pNewCommand


#-----------------------------------------------------------------------------
# Name			: CreateCommand
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateCommand(self, pSerializer, riPosition, eCategory) -> "CEntityCommand":
    pNewCommand = CEntityCommand.CreateCommand()

    if pNewCommand.Parse( pSerializer, riPosition, eCategory ) == False:
        NTL_DELETE( pNewCommand )

        #		Assert( !"pNewCommand->Parse() Fail" );

        return None

    return pNewCommand


#-----------------------------------------------------------------------------
# Name			: DestroyCommand
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyCommand(self, ppEntityCommand) -> None:
    if ppEntityCommand != None:
        if *ppEntityCommand != None:
            NTL_DELETE( *ppEntityCommand )
            *ppEntityCommand = None

    return


#*****************************************************************************
#
# End of File : CEntityCommand.cpp
#
#*****************************************************************************
