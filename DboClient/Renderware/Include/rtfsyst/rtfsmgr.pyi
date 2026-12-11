# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtfsyst/rtfsmgr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtfsyst/rtfsmgr.h` (251 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RTFSMGR_H  (preprocessor? i barely know her)
RTFSMGR_H = True

from rtfsyst import *  # noqa: F403 (it is fine)

# #if !defined(RTFS_H)

# RWPUBLIC

LASTERROR = (_rtGetFSManager().lastError)
RTFSMAN_UNLIMITED_NUM_FS = -1

#
# Typedefs

#
# \ingroup rtfsmdfatatypes
# \ref RtFSManagerCallBackCode flags that specify the callback to set
# A RtFSManagerCallBackCode is passed to the \ref RtFSManagerSetCallBack
# function.
#
# \see RtFSManagerSetCallBack
class RtFSManagerCallBackCode(IntEnum):
    RTFSM_CALLBACKCODE_ERROR = 0x01
    /**< This represents the Callback = auto()
    that will trigger the error = auto()
    callback. The file system = auto()
    manager error callback is = auto()
    triggered when a file system = auto()
    manager error occurs. This = auto()
    generally happen during = auto()
    registration or when trying to = auto()
    open a file.*/ = auto()
    RTFSM_CALLBACKCODE_ERROR_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFSManagerCallBackCode = enum RtFSManagerCallBackCode

#
# \ingroup rtfsmdatatypes
# \ref RtFSManagerError
# File System Manager Error Codes
class RtFSManagerError(IntEnum):
    RTFSM_ERROR_NOERROR = 0x01
    /**< No file system manager error.  */ = auto()
    RTFSM_ERROR_INSTALL = auto()
    /**< Install to RenderWare error.   */ = auto()
    RTFSM_ERROR_UNINSTALL = auto()
    /**< Uninstall from RenderWare error. */ = auto()
    RTFSM_ERROR_INVALIDFS = auto()
    /**< Invalid file system specified. */ = auto()
    RTFSM_ERROR_NOTREGISTRABLE = auto()
    /**< Can't register the file system. */ = auto()
    RTFSM_ERROR_NOFS = auto()
    /**< There is no file system associated = auto()
    with the file name passed. */ = auto()
    RTFSM_ERROR_FSNAMEINUSE = auto()
    /**< The file system name is already in = auto()
    use. */ = auto()
    RTFSM_ERROR_TOOMANYOPENFILES = auto()
    /**< The file system manager has reported = auto()
    that too many files were opened on = auto()
    the current file system. */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFSM_ERROR_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFSManagerError = enum RtFSManagerError

#
# \ingroup rtfsmdatatypes
# \ref RtFSManagerCallBack
# represents the generic function prototype for a file system manager
# callback.<br>
#
# \param err Error code specifying the error that occured.
# typedef void (*RtFSManagerCallBack)  ( RtFSManagerError err )

FSManagerCallBacks = struct FSManagerCallBacks

# #if !defined(DOXYGEN)
#
# RtFSManagerCallBacks
# File system manager callbacks.
@dataclass  # was a struct
class FSManagerCallBacks:
    self.errorCallBack: "RtFSManagerCallBack" = None
    /* A file system manager error
    occured. */

RtFSManager = struct RtFSManager


#
# Generic File system manager object.
# This file system allows for an arbitrary or set number of file systems.
# This is deterrmined by the maxNbFS parameter passed to RtFSManagerOpen.
@dataclass  # was a struct
class RtFSManager:
    self.fs: "RwSingleList" = None
    /**< Single link list containing the
    file systems self manager is
    managing */
    self.maxNbFS: "RwInt32" = None
    /**< Maximum number of file systems
    self manager can manage */
    self.curNbFS: "RwInt32" = None
    /**< Current number of file systems
    self manager is managing */
    self.isOpened: "RwBool" = None
    /**< Specify whether the file system
    manager is opened or not. */
    self.lastError: "RtFSManagerError" = None
    /**< Last error */
    self.CallBacks: "FSManagerCallBacks" = None
    /**< File system manager callbacks */

    #@{ 20050513 DDonSS : Threadsafe
    # #if defined USE_THREADSAFE_FSMANAGER
    # #if defined WIN32
    self.criticalSection: "CRITICAL_SECTION" = None
    # #else // defined WIN32
    self.criticalSection: "void" = None
    # #endif // defined WIN32
    # #endif defined USE_THREADSAFE_FSMANAGER
    #@} DDonSS

# #endif
# #endif /* !defined(RTFS_H) */
#
# Function Prototypes
# #if !defined(RTFS_H)
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern void *
    RwFopen( const RwChar * name, const RwChar * access)

    RwInt32: "extern" = None
    RwFclose(void *fptr)

    size_t: "extern" = None
    RwFread( void *addr, size_t size, size_t count, void *fptr)

    size_t: "extern" = None
    RwFwrite( const void *addr, size_t size, size_t count, void *fptr)

    RwInt32: "extern" = None
    RwFseek( void *fptr, long offset, RwInt32 origin)

    extern RwChar *
    RwFgets( RwChar *buffer, RwInt32 maxLen, void *fptr)

    RwInt32: "extern" = None
    RwFputs( const RwChar * buffer, void *fptr )

    RwInt32: "extern" = None
    RwFeof( void *fptr )

    RwBool: "extern" = None
    RwFexist( const RwChar * name )

    RwInt32: "extern" = None
    RwFtell( void *fptr )

    RwBool: "extern" = None
    RwFAsyncCancel( RtFile *fptr )

    RwBool: "extern" = None
    RtFSManagerOpen( RwInt32 maxNbFS )

    void: "extern" = None
    RtFSManagerClose( void )

    RwBool: "extern" = None
    RtFSManagerSetCallBack( RtFSManagerCallBackCode cbCode, RtFSManagerCallBack CallBack)

    RwBool: "extern" = None
    RtFSManagerRegister( RtFileSystem *fs )

    void: "extern" = None
    RtFSManagerUnregister( RtFileSystem *fs )

    extern RtFileSystem *
    RtFSManagerGetFileSystemFromName( RwChar *fsName )

    extern RtFile *
    RtFSManagerFOpen( const RwChar *filename, RtFileAccessFlag access, RtFSFileOpCallBack CallBack, void *CallBackData )

    extern RtFileSystem *
    RtFSManagerGetFileSystemFromFileName( const RwChar *fileName )

    void: "extern" = None
    RtFSManagerSetDefaultFileSystem( RtFileSystem *fs )

    extern RtFileSystem *
    RtFSManagerGetDefaultFileSystem( void )

    void: "extern" = None
    RtFSManagerSyncAllFilesOnFileSystem( RtFileSystem *fs )

    void: "extern" = None
    RtFSManagerSyncAllFiles( void )

    RtFSManagerError: "extern" = None
    RtFSManagerGetLastError( void )

    RwBool: "extern" = None
    _rtFSManagerIsNewFSRegistrable( void )

    RwBool: "extern" = None
    _rtFSManagerIsFSNameInUse( RwChar *fsName )

    extern RtFileSystem *
    _rtGetFileSystemFromDeviceName( const RwChar *deviceName )

    extern RtFile *
    _rtFSManagerFOpenOnFS( RtFileSystem *fs, const RwChar * name, RtFileAccessFlag access, RtFSFileOpCallBack CallBack, void *CallBackData )

    RtFSManager *
    _rtGetFSManager( void )

    RwUInt32
    TkFSManagerGetValue(RtInt64 value)

    #
    # \ingroup rtfsmdatatypes
    # \ref RtFSManagerGetLastError returns the last file system manager error.
    RtFSManagerGetLastError = lambda : LASTERROR

    # #endif /* !defined(RTFS_H) */

    # #ifdef __cplusplus
# #endif  /* cplusplus */

# RWPUBLICEND

# #endif /* FSYSMAN_H */
