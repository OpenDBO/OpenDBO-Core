# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CBaseQueue.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CBaseQueue.cpp` (823 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#///////////////////////////////////////////////////////////////////////////
#
# BaseQueue.cpp : Base Queue Class Code
#
#        Programmed by June C. Kim (cynis@hotmail.com)
#
#        Last Update 2003.6.19
#
#/////////////////////////////////////////////////////////////////////////////

#////////////////
# Header Table //
#////////////////

from stdafx import *  # noqa: F403 (it is fine)

from CBaseQueue import *  # noqa: F403 (it is fine)


#///////////////////////////////////////
# Constant Variables Definition Table //
#///////////////////////////////////////

const DWORD CBaseQueue.SIZE_MIN = BQ_SIZE_MIN
const DWORD CBaseQueue.RESIZING_FACTOR = BQ_RESIZING_FACTOR

const WORD CBaseQueue.MODE_NOP = BQ_MODE_NOPUSH
const WORD CBaseQueue.MODE_POP_BEFORE_PUSH = BQ_MODE_POP_BEFORE_PUSH
const WORD CBaseQueue.MODE_RESIZE = BQ_MODE_RESIZE

const WORD CBaseQueue.STATE_READY = BQ_STATE_READY
const WORD CBaseQueue.STATE_PUSH = BQ_STATE_PUSH
const WORD CBaseQueue.STATE_POP = BQ_STATE_POP
const WORD CBaseQueue.STATE_RESIZE = BQ_STATE_RESIZE
const WORD CBaseQueue.STATE_DISABLED = BQ_STATE_DISABLED


#//////////////////////////////
# CBaseQueue() : Constructor //
#//////////////////////////////

def __init__(self):
    Initialize()

    return


#//////////////////////////////
# ~CBaseQueue() : Destructor //
#//////////////////////////////

def __del__(self):
    Destroy()

    return


#///////////////////////////////////
# Init() : Clear Member Variables //
#///////////////////////////////////

def Initialize(self) -> None:
    m_wMode = MODE_NOP

    m_dwMaxSize = 0
    m_dwSize = 0

    m_dwHead = 0
    m_dwTail = 0

    m_lpInfoQueueBuffer = None
    m_lpDataQueueBuffer = None

    m_dwErrorCode = ERROR_SUCCESS
    m_wState = STATE_DISABLED

    return


#///////////////////////////////////
# Create() : Create Queue Buffers //
#///////////////////////////////////

def Create(self, dwMaxSize, wMode) -> "bool":
    # Check Process State

    if m_wState != STATE_DISABLED:
        self.SetLastError( ERROR_NOT_READY )

        return False

    DestroyBuffer()


    # Check & Set Parameters

    if SetMaxSize( dwMaxSize ) == False:
        return False

    if SetMode( wMode ) == False:
        return False

    # Reset Queue State

    m_wState = STATE_READY

    return True


#////////////////////////////////////////////////////////////////
# Destroy() : Destroy Queue Buffers and Clear Member Variables //
#////////////////////////////////////////////////////////////////

def Destroy(self) -> None:
    # Destroy Queue Buffers

    DestroyBuffer()

    # Clear Member Variables

    Initialize()

    return


#///////////////////////////////////////////
# DestroyBuffer() : Destroy Queue Buffers //
#///////////////////////////////////////////

def DestroyBuffer(self) -> None:
    dwIndex: "DWORD" = None

    # Set Queue State

    m_wState |= STATE_RESIZE


    # Destroy Information Queue Buffer

    if m_lpInfoQueueBuffer != None:
        for dwIndex in range(0, m_dwMaxSize):
            if m_lpInfoQueueBuffer[dwIndex] != None:
                del m_lpInfoQueueBuffer[dwIndex]
                m_lpInfoQueueBuffer[dwIndex] = None

        del m_lpInfoQueueBuffer
        m_lpInfoQueueBuffer = None


    # Destroy Data Queue Buffer

    if m_lpDataQueueBuffer != None:
        for dwIndex in range(0, m_dwMaxSize):
            if m_lpDataQueueBuffer[dwIndex] != None:
                del m_lpDataQueueBuffer[dwIndex]
                m_lpDataQueueBuffer[dwIndex] = None

        del m_lpDataQueueBuffer
        m_lpDataQueueBuffer = None


    # Reset Queue State

    m_wState &= ~STATE_RESIZE

    return


#/////////////////////////////////////
# Refresh() : Clear all Buffer Data //
#/////////////////////////////////////

def Refresh(self) -> "bool":
    # if Current Queue is empty, Do Nothing

    if m_dwSize == 0:
        return True


    # Check Process State

    if m_wState != STATE_READY:
        self.SetLastError( ERROR_NOT_READY )

        return False

    dwIndex = 0

    # Set Queue State

    m_wState |= STATE_POP


    # Clear Information Queue Buffer Data

    if m_lpInfoQueueBuffer != None:
        for dwIndex in range(0, m_dwMaxSize):
            if m_lpInfoQueueBuffer[dwIndex] != None:
                del m_lpInfoQueueBuffer[dwIndex]
                m_lpInfoQueueBuffer[dwIndex] = None


    # Clear Data Queue Buffer Data

    if m_lpDataQueueBuffer != None:
        for dwIndex in range(0, m_dwMaxSize):
            if m_lpDataQueueBuffer[dwIndex] != None:
                del m_lpDataQueueBuffer[dwIndex]
                m_lpDataQueueBuffer[dwIndex] = None


    # Update Variables

    m_dwHead = 0
    m_dwTail = 0

    m_dwSize = 0


    # Reset Queue State

    m_wState &= ~STATE_POP

    return True


#/////////////////////////////////////////
# Push() : Push Data into Queue Buffers //
#/////////////////////////////////////////

def Push(self, lpInfo, lpvData) -> "bool":
    # Check Parameters

    if lpInfo == None or lpvData == None:
        self.SetLastError( ERROR_INVALID_PARAMETER )

        return False


    # Wait for other Processes

    if m_wState != STATE_READY:
        self.SetLastError( ERROR_NOT_READY )

        return False


    # Set Queue State

    m_wState |= STATE_PUSH


    # Check Queue Capacity

    if m_dwSize == m_dwMaxSize:
        # If Current Mode is Resize Mode, Resize Queue Buffer

        if m_wMode == MODE_RESIZE:
            if AutoResize() == False:
                m_wState &= ~STATE_PUSH

                return False

        # If Current Mode is Pop Before Push Mode, Pop Data from Tail, and Push Data into Head

        elif m_wMode == MODE_POP_BEFORE_PUSH:
            del m_lpInfoQueueBuffer[m_dwTail]
            m_lpInfoQueueBuffer[m_dwTail] = None

            del m_lpDataQueueBuffer[m_dwTail]
            m_lpDataQueueBuffer[m_dwTail] = None

            m_dwTail += 1
            m_dwSize -= 1

            if m_dwTail >= m_dwMaxSize:
                m_dwTail = 0

        # If Current Mode is No Operation Mode, return false

        else:
            m_wState &= ~STATE_PUSH

            self.SetLastError( ERROR_NOT_ENOUGH_MEMORY )

            return False


    # Create Information Node

    m_lpInfoQueueBuffer[m_dwHead] = QUEUEINFO
    if m_lpInfoQueueBuffer[m_dwHead] == None:
        self.SetLastError( ERROR_OUTOFMEMORY )

        return False

    memcpy( m_lpInfoQueueBuffer[m_dwHead], lpInfo, len(QUEUEINFO) )


    # Create Data Node

    m_lpDataQueueBuffer[m_dwHead] = BYTE[lpInfo.wSize]
    if m_lpDataQueueBuffer[m_dwHead] == None:
        self.SetLastError( ERROR_OUTOFMEMORY )

        del m_lpInfoQueueBuffer[m_dwHead]
        m_lpInfoQueueBuffer[m_dwHead] = None

        return False

    memcpy( m_lpDataQueueBuffer[m_dwHead], lpvData, lpInfo.wSize )


    # Move Head Position and Validate Queue Size

    m_dwHead += 1
    m_dwSize += 1


    # If Head Position is in End of Buffer, Move to Begin of Buffer (Circular Queue)

    if m_dwHead >= m_dwMaxSize:
        m_dwHead = 0


    # Reset Queue State

    m_wState &= ~STATE_PUSH

    return True


#///////////////////////////////////////
# Pop() : Pop Data from Queue Buffers //
#///////////////////////////////////////

def Pop(self, lpInfo, lpvData) -> "bool":
    # Check Parameters

    if ( lpInfo == None ) or ( lpvData == None ):
        self.SetLastError( ERROR_INVALID_PARAMETER )

        return False


    # if Current Queue is empty, return false

    if m_dwSize == 0:
        self.SetLastError( ERROR_EMPTY )

        return False

    # Wait for other Processes

    if m_wState != STATE_READY:
        SetLastError( ERROR_NOT_READY )

        return False

    # Set Queue State

    m_wState |= STATE_POP


    # Copy Information from Queue Buffer and Remove from Buffer

    if lpInfo != None:
        memcpy( lpInfo, m_lpInfoQueueBuffer[m_dwTail], len(QUEUEINFO) )

    del m_lpInfoQueueBuffer[m_dwTail]
    m_lpInfoQueueBuffer[m_dwTail] = None


    # Copy Data from Queue Buffer and Remove from Buffer

    if lpvData != None:
        memcpy( lpvData, m_lpDataQueueBuffer[m_dwTail], lpInfo.wSize )

    del m_lpDataQueueBuffer[m_dwTail]
    m_lpDataQueueBuffer[m_dwTail] = None


    # Move Tail Position and Validate Queue Size

    m_dwTail += 1
    m_dwSize -= 1

    # If Tail Position is in Begin of Buffer, Move to End of Buffer (Circular Queue)

    if m_dwTail >= m_dwMaxSize:
        m_dwTail = 0

    # If Queue Mode is Resize Mode, Check Queue Capacity and Downsize Buffer if Needed

    if m_wMode == MODE_RESIZE:
        AutoResize()

    # Reset Queue State

    m_wState &= ~STATE_POP

    return True


#/////////////////////////////////////////////////////////////
# PushFast() : Push Data into Queue Buffers by Shallow Copy //
#/////////////////////////////////////////////////////////////

def PushFast(self, lpInfo, lpvData) -> "bool":
    # Check Parameters

    if lpInfo == None or lpvData == None:
        self.SetLastError( ERROR_INVALID_PARAMETER )

        return False


    # Wait for other Processes

    if m_wState != STATE_READY:
        SetLastError( ERROR_NOT_READY )

        return False


    # Set Queue State

    m_wState |= STATE_PUSH


    # Check Queue Capacity

    if m_dwSize == m_dwMaxSize:
        # If Current Mode is Resize Mode, Resize Queue Buffer

        if m_wMode == MODE_RESIZE:
            if AutoResize() == False:
                m_wState &= ~STATE_PUSH

                return False

        # If Current Mode is Pop Before Push Mode, Pop Data from Tail, and Push Data into Head

        elif m_wMode == MODE_POP_BEFORE_PUSH:
            del m_lpInfoQueueBuffer[m_dwTail]
            m_lpInfoQueueBuffer[m_dwTail] = None

            del m_lpDataQueueBuffer[m_dwTail]
            m_lpDataQueueBuffer[m_dwTail] = None

            m_dwTail += 1
            m_dwSize -= 1

            if m_dwTail >= m_dwMaxSize:
                m_dwTail = 0

        # If Current Mode is No Operation Mode, return false

        else:
            m_wState &= ~STATE_PUSH

            return False


    # Copy Information and Data by Using Shallow Copy

    m_lpInfoQueueBuffer[m_dwHead] = lpInfo
    m_lpDataQueueBuffer[m_dwHead] = lpvData


    # Move Head Position and Validate Queue Size

    m_dwHead += 1
    m_dwSize += 1


    # If Head Position is in End of Buffer, Move to Begin of Buffer (Circular Queue)

    if m_dwHead >= m_dwMaxSize:
        m_dwHead = 0


    # Reset Queue State

    m_wState &= ~STATE_PUSH

    return True


#///////////////////////////////////////////////////////////
# PopFast() : Pop Data from Queue Buffers by Shallow Copy //
#///////////////////////////////////////////////////////////

def PopFast(self, lpInfo, lpvData) -> "bool":
    # if Current Queue is empty, return false

    if m_dwSize == 0:
        self.SetLastError( ERROR_EMPTY )

        return False


    # Wait for other Processes

    if m_wState != STATE_READY:
        SetLastError( ERROR_NOT_READY )

        return False


    # Set Queue State

    m_wState |= STATE_POP


    # Copy Information and Data by Using Shallow Copy

    lpInfo = m_lpInfoQueueBuffer[m_dwTail]
    lpvData = m_lpDataQueueBuffer[m_dwTail]


    # Move Tail Position and Validate Queue Size

    m_dwTail += 1
    m_dwSize -= 1


    # If Tail Position is in Begin of Buffer, Move to End of Buffer (Circular Queue)

    if m_dwTail >= m_dwMaxSize:
        m_dwTail = 0


    # If Queue Mode is Resize Mode, Check Queue Capacity and Downsize Buffer if Needed

    if m_wMode == MODE_RESIZE:
        AutoResize()


    # Reset Queue State

    m_wState &= ~STATE_POP

    return True


#////////////////////////////////////////////////////////////////////////////
# SetMaxSize() : Modify Maximum Queue Buffer Size and Validate Buffer //
#////////////////////////////////////////////////////////////////////////////

def SetMaxSize(self, dwNewMaxSize) -> "bool":
    # if New Maximum Queue Size is smaller than Current Valid Queue Size, return false ( for Protect Valid data )

    if dwNewMaxSize < m_dwSize:
        self.SetLastError( ERROR_INVALID_PARAMETER )

        return False

    # Set Queue State

    m_wState |= STATE_RESIZE


    pNewInfoQueueBuffer: "LPQUEUEINFO" = None
    pNewDataQueueBuffer: "LPBYTE" = None
    dwOldIndex = m_dwTail
    dwNewIndex = 0

    # Create & Clear New Information Queue Buffer

    pNewInfoQueueBuffer = LPQUEUEINFO[dwNewMaxSize]
    if pNewInfoQueueBuffer == None:
        self.SetLastError( ERROR_OUTOFMEMORY )

        return False

    ZeroMemory( pNewInfoQueueBuffer, dwNewMaxSize * len(LPQUEUEINFO) )

    # Create & Clear New Data Queue Buffer

    pNewDataQueueBuffer = LPBYTE[dwNewMaxSize]
    if pNewDataQueueBuffer == None:
        self.SetLastError( ERROR_OUTOFMEMORY )

        del pNewInfoQueueBuffer

        return False

    ZeroMemory( pNewDataQueueBuffer, dwNewMaxSize * len(LPBYTE) )


    # In valid Scoope, Copy Inforamtion and Data to New Queue Buffer from Old Queue Buffer

    while m_dwSize > 0:
        pNewInfoQueueBuffer[dwNewIndex] = m_lpInfoQueueBuffer[dwOldIndex]
        m_lpInfoQueueBuffer[dwOldIndex] = None

        pNewDataQueueBuffer[dwNewIndex] = m_lpDataQueueBuffer[dwOldIndex]
        m_lpDataQueueBuffer[dwOldIndex] = None

        dwNewIndex += 1
        dwOldIndex += 1

        if dwOldIndex >= m_dwMaxSize:
            dwOldIndex = 0

        m_dwSize -= 1

    # Delete Old Queue Buffers

    del m_lpInfoQueueBuffer
    del m_lpDataQueueBuffer


    # Update Variables

    m_dwHead = dwNewIndex
    m_dwTail = 0

    m_dwMaxSize = dwNewMaxSize
    m_dwSize = dwNewIndex


    # Set New Queue Buffers

    m_lpInfoQueueBuffer = pNewInfoQueueBuffer
    m_lpDataQueueBuffer = pNewDataQueueBuffer

    # Reset State

    m_wState &= ~STATE_RESIZE

    return True


#/////////////////////////////////
# SetMode() : Modify Queue Mode //
#/////////////////////////////////

def SetMode(self, wNewMode) -> "bool":
    match wNewMode:
        case MODE_NOP:
            m_wMode = MODE_NOP

            break

        case MODE_POP_BEFORE_PUSH:
            m_wMode = MODE_POP_BEFORE_PUSH

            break

        case MODE_RESIZE:
            m_wMode = MODE_RESIZE

            break

        case _:
            self.SetLastError( ERROR_INVALID_PARAMETER )

            return False

    return True


#//////////////////////////////////////////////////////////////////////////////////////////////////
# AutoResize() : Check Queue Capacity, Calculate New Queue Buffer Size, and Resize Queue Buffers //
#//////////////////////////////////////////////////////////////////////////////////////////////////

def AutoResize(self) -> "bool":
    # If Queue Buffers are in Full Capacity( X >= 100% ), Upsize( x(1 << RESIZING_FACTOR) ) Queue Buffers
    if m_dwSize >= m_dwMaxSize:
        return SetMaxSize( m_dwMaxSize << RESIZING_FACTOR )
    # If Queue Buffers are in Low Capacity( X < ( 100% >> RESIZING_FACTOR) ), Downsize( x(1 >> RESIZING_FACTOR) ) Queue Buffers
    elif ( m_dwSize > ( SIZE_MIN << RESIZING_FACTOR ) ) and ( m_dwSize < ( m_dwMaxSize >> RESIZING_FACTOR ) ):
        return SetMaxSize( m_dwSize >> RESIZING_FACTOR )

    # If Queue Buffers are in Proper Capacity ( 100% >> RESIZING_FACTOR) < X < 100%, Do Nothing

    return True


#////////////////////////////////////////////////////////////////////////////
#
# End of File : BaseQueue.cpp
#
#////////////////////////////////////////////////////////////////////////////
