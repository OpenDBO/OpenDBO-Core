# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtfsyst.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtfsyst.h` (1031 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef RTFS_H  (preprocessor? i barely know her)
RTFS_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# ---- start: ./rtfsyst.h----
# #ifndef RTFSYST_H
RTFSYST_H = True

#
# \defgroup rtfsdatatypes Data Types
# \ingroup  rtfsyst
#
# RenderWare File System Data Types.
#
# File System Header
#
# \ingroup rtfsdatatypes
# \ref RTFS_MAX_NAME_LENGTH is the maximum length of a file system name,
# including the trailing 0 byte. The file system name passed to any
# OS-specific file system must not exceed RTFS_MAX_NAME_LENGTH (please
# refer to the OS-specific documentation for more information).
RTFS_MAX_NAME_LENGTH = 5 /* File system name length */
RTFS_DEFAULTFILEPRIORITY = 2

# Verbose Function for debug messages
# #ifdef RTFSYSVERBOSE
RtFileSystemVerboseMessage = lambda f, m: RwDebugSendMessage(rwDEBUGMESSAGE,f,m)
# #else
RtFileSystemVerboseMessage = lambda f, m: None
# #endif

#
# Enumerations
#
# \ingroup rtfsdatatypes
# \ref RtFileAccessFlag
# File Access Flags.
class RtFileAccessFlag(IntEnum):
    RTFILE_ACCESS_OPEN_READ = 0x1
    /**< Flag specifying that a file will = auto()
    be opened in read mode. */ = auto()
    RTFILE_ACCESS_OPEN_WRITE = 0x2
    /**< Flag specifying that a file will = auto()
    be opened in write mode.*/ = auto()
    RTFILE_ACCESS_OPEN_CREATE = 0x4
    /**< Flag specifying that a file will = auto()
    be created if it does not exist.*/ = auto()
    RTFILE_ACCESS_OPEN_APPEND = 0x8
    /**< Flag specifying that all write = auto()
    will be appended to the file. */ = auto()
    RTFILE_ACCESS_OPEN_ASYNC = 0x10
    /**< Flag specifying that a file will = auto()
    be opened asynchronously. */ = auto()
    RTFILE_ACCESS_NO_BUFFERING = 0x20
    /**< Flag specifying that the file will = auto()
    not be automatically buffered = auto()
    (PS2 only).*/ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFILE_ACCESS_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileAccessFlag = enum RtFileAccessFlag

#
# \ingroup rtfsdatatypes
# \ref RtFileSystemStatus
# File System Status Codes.
class RtFileSystemStatus(IntEnum):
    RTFS_STATUS_NOTREADY = 0x01
    /**< The file system is not ready. */ = auto()
    RTFS_STATUS_READY = auto()
    /**< The file system is ready to accept = auto()
    commands. */ = auto()
    RTFS_STATUS_DOOROPEN = auto()
    /**< The drive door is detected as being = auto()
    open. */ = auto()
    RTFS_STATUS_NOMEDIA = auto()
    /**< There is no disc in the drive. */ = auto()
    RTFS_STATUS_WRONGMEDIA = auto()
    /**< The wrong disc is in the drive. */ = auto()
    RTFS_STATUS_RETRYING = auto()
    /**< The filesystem is having problems = auto()
    completing an operation. */ = auto()
    RTFS_STATUS_FATAL = auto()
    /**< Fatal Error */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFS_STATUS_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileSystemStatus = enum RtFileSystemStatus

#
# \ingroup rtfsdatatypes
# \ref RtFileError
# File Error Codes.
class RtFileError(IntEnum):
    RTFILE_ERROR_NOERROR = 0x01
    /**< The last operation completed = auto()
    successfully. */ = auto()
    RTFILE_ERROR_FILESYSTEM = auto()
    /**< The last operation failed because of a = auto()
    file system error. */ = auto()
    RTFILE_ERROR_FILE = auto()
    /**< The last operation failed because of = auto()
    an internal error with this file. */ = auto()
    RTFILE_ERROR_DISKFULL = auto()
    /**< The last write operation failed = auto()
    because the disk was full. */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFILE_ERROR_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileError = enum RtFileError

#
# \ingroup rtfsdatatypes
# \ref RtFileSystemError
# File System Error Codes.
class RtFileSystemError(IntEnum):
    RTFS_ERROR_NOERROR = 0x01
    /**< No error */ = auto()
    RTFS_ERROR_TOOMANYFILESYSTEMS = auto()
    /**< Too many file systems have been = auto()
    registered (set during file system initialization). */ = auto()
    RTFS_ERROR_FILENOTFOUND = auto()
    /**< File not found error (set during a file open operation).*/ = auto()
    RTFS_ERROR_WRITEPROTECTED = auto()
    /**< Write protected device (set during a file open operation).*/ = auto()
    RTFS_ERROR_FILENAMETOOLONG = auto()
    /**< File name is too long (set during a file open operation).*/ = auto()
    RTFS_ERROR_FILESYSTEMNAMEINUSE = auto()
    /**< The file system name is already in use = auto()
    (set during file system initialization). */ = auto()
    RTFS_ERROR_FILESYSTEMDEVICENAMEREGISTERED = auto()
    /**< A file system has already = auto()
    been registered for this = auto()
    device name */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFS_ERROR_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileSystemError = enum RtFileSystemError

#
# \ingroup rtfsdatatypes
# \ref RtFSFileOperation
# File System Operations. These are passed to the outstanding operation
# callback for each asynchronous operation.
class RtFSFileOperation(IntEnum):
    RTFS_FILEOP_NONE = 0x01
    /**< There are no outstanding operations. */ = auto()
    RTFS_FILEOP_OPEN = auto()
    /**< Notifies an open operation. */ = auto()
    RTFS_FILEOP_CLOSE = auto()
    /**< Notifies an close operation. */ = auto()
    RTFS_FILEOP_SEEK = auto()
    /**< Notifies a seek operation.  */ = auto()
    RTFS_FILEOP_READ = auto()
    /**< Notifies a read operation.  */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFS_FILEOP_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RtFSFileOperation = enum RtFSFileOperation



#
# \ingroup rtfsdatatypes
# \ref RtFileSeekMethod
# File System Seek Method.
class RtFileSeekMethod(IntEnum):
    RTFILE_POS_BEGIN = 0x01
    /**< Seek from the start of the file. */ = auto()
    RTFILE_POS_CURRENT = auto()
    /**< Seek from the current file pointer = auto()
    position. */ = auto()
    RTFILE_POS_END = auto()
    /**< Seek from the end of the file. */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFILE_POS_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileSeekMethod = enum RtFileSeekMethod

#
# \ingroup rtfsdatatypes
# \ref RtFileStatus
# File System Status.
class RtFileStatus(IntEnum):
    RTFILE_STATUS_CLOSED = 0x01
    /**< The file is not in use. */ = auto()
    RTFILE_STATUS_READY = auto()
    /**< The file is ready to accept = auto()
    commands. */ = auto()
    RTFILE_STATUS_BUSY = auto()
    /**< The file is performing an operation.*/ = auto()
    RTFILE_STATUS_ERROR = auto()
    /**< The last command did not complete = auto()
    successfully = auto()
    use GetLastError to = auto()
    determine the error. However = auto()
    the = auto()
    file is ready to accept commands. */ = auto()
    RTFILE_STATUS_OPENING = auto()
    /**< The file is in the process of being = auto()
    opened */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFILE_STATUS_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileStatus = enum RtFileStatus

#
# \ingroup rtfsdatatypes
# \ref RtFileSystemCallBackCode represents the file system callback codes.
#
# \see RtFileSystemSetCallBack
class RtFileSystemCallBackCode(IntEnum):
    RTFS_CALLBACKCODE_FSREGISTER = 0x01
    /**< File system registration = auto()
    callback code. This callback = auto()
    will be triggered when a file = auto()
    system is registered = auto()
    successfully. This typically = auto()
    happens during a call to = auto()
    \ref RtFSManagerRegister. */ = auto()
    RTFS_CALLBACKCODE_FSUNREGISTER = auto()
    /**< File system unregistration = auto()
    callback code. This callback = auto()
    will be triggered when a file = auto()
    system is unregistered. This = auto()
    typically happens during a = auto()
    call to = auto()
    \ref RtFSManagerUnregister. = auto()
    */ = auto()
    # Ensures sizeof(enum) == sizeof(RwInt32))
    RTFS_CALLBACKCODE_TYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtFileSystemCallBackCode = enum RtFileSystemCallBackCode

#
# Forward declaration (Typedef)
RtFileSystem = struct RtFileSystem
RtFile = struct RtFile

_rtInt64 = struct _rtInt64

#
# \ingroup rtfsdatatypes
# \struct _rtInt64
# 64-bit type used by compilers that have no 64-bit support.
@dataclass  # was a struct
class _rtInt64:
    self.low: "RwInt32" = None
    /**< Low part of the 64-bit number */
    self.high: "RwInt32" = None
    /**< High part of the 64-bit number */

RtInt64 = union RtInt64

#
# \ingroup rtfsdatatypes
# \struct RtInt64
# 64-bit integer type.
class RtInt64:
    # #ifdef SKY2_DRVMODEL_H
    RWALIGN(RwInt64 supportValue, 16); /**< Used by compilers with 64-bit support */
    RWALIGN(_rtInt64 noSupportValue, 16);/**< Used by compilers with no 64-bit support*/
    # #else /* SKY2_DRVMODEL_H */
    self.supportValue: "RwInt64" = None
    /**< Used by compilers with 64-bit support */
    self.noSupportValue: "_rtInt64" = None
    /**< Used by compilers with no 64-bit support*/
    # #endif /* SKY2_DRVMODEL_H */

#
# Function Pointer Typedefs

#
# \ingroup rtfsdatatypes
# \ref RtFileOpenFunc
# represents the function used to open a specific file in a defined file
# system.
#
# \param fs The file system on which this file will be opened.
# \param file The file object used to open the file.
# \param filename Name of the file.
# \param flags Flags used to open the file.
# \return An error if the open operation failed, or RTFS_ERROR_NOERROR on
# success.
# typedef RtFileSystemError (*RtFileOpenFunc)  (  RtFileSystem  *fs, RtFile        *file, const RwChar  *filename, RwUInt32       flags)

#
# \ingroup rtfsdatatypes
# \ref RtFileCloseFunc
# represents the function used to close a specific file in a defined file
# system.
#
# \param file The file object used to open the file.
# typedef void (*RtFileCloseFunc) ( RtFile *file )

#
# \ingroup rtfsdatatypes
# \ref RtFileReadFunc
# represents the function used to read a file.
#
# \param file The file object used to open the file.
# \param pBuffer The buffer used to read the file.
# \param nBytes The number of bytes to used to read the file.
# \return The number of bytes read.
# typedef RwUInt32 (*RtFileReadFunc) ( RtFile      *file, void        *pBuffer, RwUInt32     nBytes )

#
# \ingroup rtfsdatatypes
# \ref RtFileWriteFunc
# represents the function used to write to a file.
#
# \param file The file object used to write to the file.
# \param pBuffer The buffer used to read the file to the file.
# \param nBytes The number of bytes used to write to the file.
# \return Returns The number of bytes written to the file.
# typedef RwUInt32 (*RtFileWriteFunc) ( RtFile      *file, const void  *pBuffer, RwUInt32     nBytes )

#
# \ingroup rtfsdatatypes
# \ref RtFileSetPositionFunc
# represents the function used to set the pointer position in a file.
#
# \param file The file object .
# \param nOffset File offset.
# \param fPosition Position to calculate the actual offset from.
# \ref RtFile
# \ref RtFileSeekMethod
# \return The new file position
# typedef RtInt64 (*RtFileSetPositionFunc) ( RtFile            *file, RwInt32            nOffset, RtFileSeekMethod   fPosition)

#
# \ingroup rtfsdatatypes
# \ref RtFileSyncFunc
# represents the function used to determine whether an operation is complete
# (blocking if necessary).
#
# \param file The file object used.
# \param block TRUE if blocking, FALSE otherwise.
# \ref RtFile
# \return The file status
#
# \see RtFileStatus
# typedef RtFileStatus (*RtFileSyncFunc) ( RtFile *file, RwBool block )

#
# \ingroup rtfsdatatypes
# \ref RtFileAbortFunc
# represents the function used to cancel any outstanding asynchronous
# operation as rapidly as possible.
#
# \param file The file object used.
# \return TRUE if successful, FALSE otherwise.
# typedef RwBool (*RtFileAbortFunc) ( RtFile *file )

#
# \ingroup rtfsdatatypes
# \ref RtFileEofFunc
# represents the function used to determine whether the file pointer is at the
# end of the file.
#
# \param file The file object used.
# \return TRUE if EOF, FALSE otherwise.
# typedef RwBool (*RtFileEofFunc) ( RtFile *file )

#
# \ingroup rtfsdatatypes
# \ref RtFileSystemGetFileFunc
# represents the function used to get a file object from a specific file
# system.<br><br>
# This function must be implemented by any custom file system.
#
# \param fs    The file system to get the file from (note that there may.
# be several of the same file systems registered, with different
# names and device names).
# \param index Index from which to get the object.
# \return      A pointer to an available RtFile object, NULL otherwise.
# typedef RtFile * (*RtFileSystemGetFileFunc)  ( RtFileSystem *fs, RwUInt32 index )
#
# \ingroup rtfsdatatypes
# \ref RtFileSystemGetDeviceNameFunc
# represents the function used to get a specific device name from a file
# system.<br><br>
# This function must be implemented by any custom file system.
#
# \param fs    The file system to get the file from (note that there may.
# be several of the same file systems registered, with different
# names and device names).
# \return      The device name.
# typedef RwChar * (*RtFileSystemGetDeviceNameFunc) ( RtFileSystem *fs )

#
# \ingroup rtfsdatatypes
# \ref RtFileGetStatusFunc
# returns the status of this file system. This is used in asynchronous mode.
#
# \return The file system status.
# typedef RtFileStatus (*RtFileGetStatusFunc)  ( RtFile *file )

#
# \ingroup rtfsdatatypes
# \ref RtFileExistsFunc
# represents the function used to determine whether a file exists.<br><br>
# This function must be implemented by any custom file system.
#
# \param fs       The file system on which to check whether the file
# exists.
# \param fileName Name of the file to check.
# \return TRUE if the file exists, FALSE otherwise
# typedef RwBool (*RtFileExistsFunc)       ( RtFileSystem *fs, const RwChar *fileName )

#
# \ingroup rtfsdatatypes
# \ref RtFileSystemCloseFunc
# represents the function used to close a file system.<br>
# This function must be implemented by any custom file system.
#
# \param fs  The file system to close.
# typedef void (*RtFileSystemCloseFunc) ( RtFileSystem *fs )

#
# \ingroup rtfsdatatypes
# \ref RtFileSystemCallBack
# is the generic file system callback function prototype.
# The file system currently allows you to set a callback
# that will be triggered on file system registration and
# unregistration (see \ref RtFileSystemCallBackCode).
#
# \param fsName  The file system name.
# typedef void (*RtFileSystemCallBack) ( RwChar *fsName )

#
# \ingroup rtfsmdatatypes
# \ref RtFSFileOpCallBack
# represents the generic function prototype for a file system manager
# file operation callback.
#
# \param file      File handle.
# \param size      File size.
# \param status    File status.
# \param fileOp    Current outstanding file operation.
# \param data      Optional data passed back to the callback.
# typedef void (*RtFSFileOpCallBack)( void              *file, RwUInt32           size, RwUInt32           status, RtFSFileOperation  fileOp, void              *data )


#
# Structure Definition

rtFileSystemCallBacks = struct rtFileSystemCallBacks

# #if !defined(DOXYGEN)

#
# rtfsdatatypes
# RtFileSystemCallBacks
# File System Callbacks.
@dataclass  # was a struct
class rtFileSystemCallBacks:
    self.registerCallBack: "RtFileSystemCallBack" = None
    /**< Triggered on successful
    file system registration. */
    self.unregisterCallBack: "RtFileSystemCallBack" = None
    /**< Triggered on successful
    file system unregistration.*/
# #endif

RtFileSystemFileFunctionTable = struct RtFileSystemFileFunctionTable
#
# \ingroup rtfsdatatypes
# \struct RtFileSystemFileFunctionTable
# The file system function table contains all the file operations a file
# system can perform.
@dataclass  # was a struct
class RtFileSystemFileFunctionTable:
    self.open: "RtFileOpenFunc" = None
    /**< Open method triggered
    when opening a file. */
    self.close: "RtFileCloseFunc" = None
    /**< Close method triggered
    when closing a file. */
    self.read: "RtFileReadFunc" = None
    /**< Read method triggered
    when reading from a file.*/
    self.write: "RtFileWriteFunc" = None
    /**< Write method triggered
    when writing to a file. */
    self.setPosition: "RtFileSetPositionFunc" = None
    /**< SetPosition method
    triggered when setting a
    file pointer position. */
    self.sync: "RtFileSyncFunc" = None
    /**< Sync method that must be
    called when using an
    asynchronous operation.*/
    self.abort: "RtFileAbortFunc" = None
    /**< Abort method called when
    an operation needs to be
    aborted. */
    self.isEOF: "RtFileEofFunc" = None
    /**< EOF method called when
    checking for the end of a
    file. */
    self.getStatus: "RtFileGetStatusFunc" = None
    /**< GetStatus triggered when
    the current status of a
    file needs to be known. */
    self.fExists: "RtFileExistsFunc" = None
    /**< ANSI-C file system
    specific file exists. */

#
# \ingroup rtfsdatatypes
# \struct RtFile
# This is the base file object used by the file system.
@dataclass  # was a struct
class RtFile:
    self.length: "RtInt64" = None
    /**< The length of self file.*/
    self.position: "RtInt64" = None
    /**< The file pointer
    position.*/
    self.initialPos: "RtInt64" = None
    /**< File position before a
    read. Internal use.*/

    self.isAsync: "RwBool" = None
    /**< Has self file been
    opened in asynchronous
    mode (True if yes, False otherwise). */
    self.priority: "RwInt32" = None
    /**< The file priority. */
    self.status: "RtFileStatus" = None
    /**< The current status of
    self file. */
    self.error: "RtFileError" = None
    /**< The error code
    corresponding to a
    possible error that
    occured on self file. */
    self.outstandingFileOp: "RtFSFileOperation" = None
    /**< This is the current
    self.operation: "asynchronous" = None
    being executed. */
    self.outstandingSize: "RwUInt32" = None
    /**< Size passed back to
    self.outstanding: "the" = None
    callback */
    self.outstandingCB: "RtFSFileOpCallBack" = None
    /**< Callback triggered
    when the outstanding
    operation completes.*/
    self.outstandingCBData: "void" = None
    /**< Data passed back to
    self.outstanding: "the" = None
    callback */
    self.fileSystem: "RtFileSystem" = None
    /**< The file system self file
    belongs to. */

#
# \ingroup rtfsdatatypes
# \struct RtFileSystem
# This is the generic file system object. Each file system is handled by the
# file system manager.
@dataclass  # was a struct
class RtFileSystem:
    self.next: "RwSLLink" = None
    /**< Pointer to next file
    system in the file
    system list. */
    self.maxNbOpenFiles: "RwInt32" = None
    /**< Maximum number of
    self.opened: "concurrently" = None
    files. */
    self.status: "RtFileSystemStatus" = None
    /**< File system status */
    self.deviceName: "RwChar" = None
    /**< User defined file
    system device name.*/
    self.defaultToAsync: "RwBool" = None
    /**< If True, default all
    operations to asynchronous,
    use \ref
    RtFileSystemDefaultToAsync
    to set self variable. */

    self.fsGetObject: "RtFileSystemGetFileFunc" = None
    /**< Get a file object
    from self file system
    (to be implemented by each custom file system). */
    self.fsClose: "RtFileSystemCloseFunc" = None
    /**< Perform some file
    system specific free
    operations. */
    self.fsGetDeviceName: "RtFileSystemGetDeviceNameFunc" = None
    /**< Return the actual
    device name, i.e. not
    the user defined one
    for self file system.*/
    self.CallBacks: "rtFileSystemCallBacks" = None
    /**< File system callbacks.*/
    self.fsFileFunc: "RtFileSystemFileFunctionTable" = None
    /**< File system file
    function table. */
    self.name = [None] * RTFS_MAX_NAME_LENGTH  # was RwChar[RTFS_MAX_NAME_LENGTH]
    /**< File system
    name \see
    RTFS_MAX_NAME_LENGTH. */

#
# Function Prototypes
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


    RtFileSystemError: "extern" = None
    _rtFSInit( RtFileSystem *fs, RwInt32 maxNbFiles, RwChar fsName[RTFS_MAX_NAME_LENGTH], RwChar *deviceName )


    extern const RwChar *
    _rtGetFileNameFromDeviceName( const RwChar *fileName )

    extern RwChar *
    _rtFSBuildFileName( RwChar *buffer, RwInt32 bufferLength, const RwChar *driveName, const RwChar *filePath, RwChar separator)

    RwBool: "extern" = None
    _rtFSFileExists( RtFileSystem *fs, const RwChar *fileName )

    RwBool: "extern" = None
    _rtFSIsEOF( RtFile *file )

    RwBool: "extern" = None
    RtFileSystemSetCallBack( RtFileSystem *fs, RtFileSystemCallBackCode cbCode, RtFileSystemCallBack CallBack )

    RtFileSystemCallBack: "extern" = None
    RtFileSystemGetCallBack( RtFileSystem *fs, RtFileSystemCallBackCode cbCode )

    void: "extern" = None
    _rtFileSystemTriggerCallBack( RtFileSystem *fs, RtFileSystemCallBackCode cbCode )

    RtFileSystemError: "extern" = None
    RtFileSystemSetDeviceName( RtFileSystem *fs, RwChar *deviceName )

    extern RwChar *
    RtFileSystemGetDeviceName( RtFileSystem *fs )

    void: "extern" = None
    RtFileSystemDefaultToAsync( RtFileSystem *fs, RwBool isAsync )

    RwBool: "extern" = None
    RtFileSystemIsDefaultedToAsync( RtFileSystem *fs )

    RtFileSystemStatus: "extern" = None
    RtFileSystemGetStatus( RtFileSystem *fs )

    void: "extern" = None
    RtFileSystemSetOutstandingOpCallback( RtFile *file, RtFSFileOpCallBack CallBack, void *CallBackData)

    void: "extern" = None
    rtFSTriggerFileOutstandingOpCallback( RtFile *file )


    # #if (defined(WIN32) || defined(MACOS) || defined(PSP_DRVMODEL_H))
    _GetPosition = lambda _file: None
    ((_file).position.noSupportValue.low)
    _GetSize = lambda _file: None
    ((_file).length.noSupportValue.low)
    # #else
    _GetPosition = lambda _file: None
    ((_file).position.supportValue)
    _GetSize = lambda _file: None
    ((_file).length.supportValue)
    # #endif

    #
    # \ingroup rtfsdatatypes
    # \ref RtFileSystemGetFilePosition returns the file position as a RwInt32.
    # _file must be a pointer to a valid RtFile.
    RtFileSystemGetFilePosition = lambda _file: _GetPosition(_file)
    #
    # \ingroup rtfsdatatypes
    # \ref RtFileSystemGetFileSize returns the file size as a RwInt32.
    # _file must be a pointer to a valid RtFile.
    RtFileSystemGetFileSize = lambda _file: _GetSize(_file)

    #
    # \ingroup rtfsdatatypes
    # \ref RtFileSystemGetFileLastError returns the last set file error.
    # _file must be a pointer to a valid RtFile.
    RtFileSystemGetFileLastError = lambda _file: ((_file).error)

    #
    # \ingroup rtfsdatatypes
    # \ref RtFileSystemGetFileStatus returns the current file status.
    # _file must be a pointer to a valid RtFile.
    RtFileSystemGetFileStatus = lambda _file: ((_file).status)

    # #ifdef __cplusplus
# #endif  /* cplusplus */

# #endif  /* FSYSTEM_H */

# ---- end: ./rtfsyst.h----
# ---- start: ./rtfsmgr.h----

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
# #endif
#
# Function Prototypes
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


    # #ifdef __cplusplus
# #endif  /* cplusplus */

# ---- end: ./rtfsmgr.h----

# ---- start: ./win/fsystplatform.h----
# ---- start: ./win/rtfswin.h----

#
# \defgroup rtfswin Windows
# \ingroup  rtfsyst
#
# The Windows file system allows for synchronous and asynchronous file
# operations to be performed. This file system uses a driver internal
# read and write bufferring system.
# Asynchronous file operations are not supported on Windows Me/98/95.

#
# \defgroup rtfswindatatypes Data Types
# \ingroup  rtfswin
#
# Windows File System Data Types.
import windows  # surely this is on PyPI

WIN_FS_MAX_PATH_LENGTH = 256
WIN_SECTOR_SIZE_MAX = 2048

RtWinFile = struct RtWinFile
#
# \ingroup rtfswindatatypes
# \struct RtWinFile
# File object used by the Windows file system. It describes the current state
# of a specific file on the Windows file system.
@dataclass  # was a struct
class RtWinFile:
    self.file: "RtFile" = None
    /**< Parent \ref RtFile object. */
    self.fp: "HANDLE" = None
    /**< Windows file handle. */
    self.overlap: "OVERLAPPED" = None
    /**< Structure for dealing with asynchronous
    file loading. */
    self.eventHandle: "HANDLE" = None
    /**< Event handle for dealing with asynchronous
    file loading. */

RtWinFileSystem = struct RtWinFileSystem
#
# \ingroup rtfswindatatypes
# \struct RtWinFileSystem
# This represents the Windows file system. The Windows file system
# contains a number of Windows specific files. This number is specified
# during the initialization (see \ref RtWinFSystemInit).
@dataclass  # was a struct
class RtWinFileSystem:
    self.wfs: "RtFileSystem" = None
    /**< Parent \ref RtFileSystem object. */
    self.sectorSize: "RwUInt32" = None
    /**< Sector size for self file system. */
    self.files: "RtWinFile" = None
    /**< Windows file system files. */

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


    RtFileSystem *
    RtWinFSystemInit( RwInt32 maxNbOpenFiles, RwChar *deviceName, RwChar *fileSystemName )

    # #ifdef __cplusplus
# #endif  /* cplusplus */

# ---- end: ./win/rtfswin.h----

section: "CRITICAL_SECTION" = None

RTFS_INITIALIZE_INTERRUPT_HANDLING = InitializeCriticalSection(section)
RTFS_DISABLE_INTERRUPT = EnterCriticalSection(section)
RTFS_ENABLE_INTERRUPT = LeaveCriticalSection(section)
RTFS_SHUTDOWN_INTERRUPT_HANDLING = DeleteCriticalSection(section)

# ---- end: ./win/fsystplatform.h----

# #endif /* RTFS_H */
