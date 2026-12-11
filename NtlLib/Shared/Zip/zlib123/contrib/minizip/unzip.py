# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/unzip.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/unzip.c` (1599 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# unzip.c -- IO for uncompress .zip files using zlib
# Version 1.01e, February 12th, 2005
#
# Copyright (C) 1998-2005 Gilles Vollant
#
# Read unzip.h for more info

# Decryption code comes from crypt.c by Info-ZIP but has been greatly reduced in terms of
# compatibility with older software. The following is from the original crypt.c. Code
# woven in by Terry Thorsen 1/2003.
#
# Copyright (c) 1990-2000 Info-ZIP.  All rights reserved.
#
# See the accompanying file LICENSE, version 2000-Apr-09 or later
# (the contents of which are also included in zip.h) for terms of use.
# If, for some reason, all these files are missing, the Info-ZIP license
# also may be found at:  ftp://ftp.info-zip.org/pub/infozip/license.html
#
# crypt.c (full version) by Info-ZIP.      Last revised:  [see crypt.h]
#
# The encryption/decryption parts of this source code (as opposed to the non-echoing password parts) were originally written in Europe.  The
# whole source package can be freely distributed, including from the USA.
# (Prior to January 2000, re-export from the US was a violation of US law.)

#
# This encryption code is a direct transcription of the algorithm from
# Roger Schlafly, described by Phil Katz in the file appnote.txt.  This
# file (appnote.txt) is distributed with the PKZIP program (even in the version without encryption capabilities).


import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)
from unzip import *  # noqa: F403 (it is fine)

# #ifdef STDC  (preprocessor? i barely know her)
import stddef  # surely this is on PyPI
import string  # surely this is on PyPI
import stdlib  # surely this is on PyPI
# #endif
# #ifdef NO_ERRNO_H
errno: "int" = None
# #else
import errno  # surely this is on PyPI
# #endif


# #ifndef local
local = static
# #endif
# compile with -Dlocal if your debugger can't find static symbols


# #ifndef CASESENSITIVITYDEFAULT_NO
# #if !defined(unix) && !defined(CASESENSITIVITYDEFAULT_YES)
CASESENSITIVITYDEFAULT_NO = True
# #endif
# #endif


# #ifndef UNZ_BUFSIZE
UNZ_BUFSIZE = (16384)
# #endif

# #ifndef UNZ_MAXFILENAMEINZIP
UNZ_MAXFILENAMEINZIP = (256)
# #endif

# #ifndef ALLOC
ALLOC = lambda size: (malloc(size))
# #endif
# #ifndef TRYFREE
TRYFREE = lambda p: {if free(p);}
# #endif

SIZECENTRALDIRITEM = (0x2e)
SIZEZIPLOCALHEADER = (0x1e)




const char unz_copyright[] =
" unzip 1.01 Copyright 1998-2004 Gilles Vollant - http://www.winimage.com/zLibDll"

# unz_file_info_interntal contain internal info about a file in zipfile
@dataclass  # was a struct
class unz_file_info_internal_s:
    self.offset_curfile: "uLong" = None
    /* relative offset of local header 4 bytes */


# file_in_zip_read_info_s contain internal information about a file in zipfile,
# when reading and decompress it
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    read_buffer: "char" = None
    /* internal buffer for compressed data */
    stream: "z_stream" = None
    /* zLib stream structure for inflate */

    pos_in_zipfile: "uLong" = None
    /* position in byte on the zipfile, for fseek*/
    stream_initialised: "uLong" = None
    /* flag set if stream structure is initialised*/

    offset_local_extrafield: "uLong" = None
    /* offset of the local extra field */
    size_local_extrafield: "uInt" = None
    /* size of the local extra field */
    pos_local_extrafield: "uLong" = None
    /* position in the local extra field in read*/

    crc32: "uLong" = None
    /* crc32 of all data uncompressed */
    crc32_wait: "uLong" = None
    /* crc32 we must obtain after decompress all */
    rest_read_compressed: "uLong" = None
    /* number of byte to be decompressed */
    rest_read_uncompressed: "uLong" = None
    /*number of byte to be obtained after decomp*/
    z_filefunc: "zlib_filefunc_def" = None
    filestream: "voidpf" = None
    /* io structore of the zipfile */
    uLong compression_method; /* compression method (0==store) */
    uLong byte_before_the_zipfile;/* byte before the zipfile, (>0 for sfx)*/
    raw: "int" = None


# unz_s contain internal information about the zipfile
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    z_filefunc: "zlib_filefunc_def" = None
    filestream: "voidpf" = None
    /* io structore of the zipfile */
    gi: "unz_global_info" = None
    /* public global information */
    uLong byte_before_the_zipfile;/* byte before the zipfile, (>0 for sfx)*/
    num_file: "uLong" = None
    /* number of the current file in the zipfile*/
    pos_in_central_dir: "uLong" = None
    /* pos of the current file in the central dir*/
    current_file_ok: "uLong" = None
    /* flag about the usability of the current file*/
    central_pos: "uLong" = None
    /* position of the beginning of the central dir*/

    size_central_dir: "uLong" = None
    /* size of the central directory */
    offset_central_dir: "uLong" = None
    /* offset of start of central directory with
    respect to the starting disk number */

    cur_file_info: "unz_file_info" = None
    /* public info about the current file in zip*/
    cur_file_info_internal: "unz_file_info_internal" = None
    /* private info about it*/
    pfile_in_zip_read: "file_in_zip_read_info_s" = None
    /* structure about the current
    file if we are decompressing it */
    encrypted: "int" = None
    # #ifndef NOUNCRYPT
    keys = [None] * 3  # was long[3]
    /* keys defining the pseudo-random sequence */
    pcrc_32_tab: "long" = None
    # #endif


# #ifndef NOUNCRYPT
from crypt import *  # noqa: F403 (it is fine)
# #endif

# ===========================================================================
# Read a byte from a gz_stream; update next_in and avail_in. Return EOF
# for end of file.
# IN assertion: the stream s has been sucessfully opened for reading.


def OF(pi) -> "local int unzlocal_getByte": ...

def unzlocal_getByte(pzlib_filefunc_def, filestream, pi) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
pi: "int" = None
    c: "char" = None
    err = ZREAD(*pzlib_filefunc_def,filestream,c,1)
    if err==1:
        *pi = c
        return UNZ_OK
    else:
        if ZERROR(*pzlib_filefunc_def,filestream):
            return UNZ_ERRNO
        else:
            return UNZ_EOF


# ===========================================================================
# Reads a long in LSB order from the given gz_stream. Sets
def OF(pX) -> "local int unzlocal_getShort": ...

def unzlocal_getShort(pzlib_filefunc_def, filestream, pX) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
pX: "uLong" = None
    x: "uLong" = None
    i: "int" = None
    err: "int" = None

    err = unzlocal_getByte(pzlib_filefunc_def,filestream,i)
    x = i

    if err==UNZ_OK:
        err = unzlocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<8

    if err==UNZ_OK:
        *pX = x
    else:
        *pX = 0
    return err

def OF(pX) -> "local int unzlocal_getLong": ...

def unzlocal_getLong(pzlib_filefunc_def, filestream, pX) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
pX: "uLong" = None
    x: "uLong" = None
    i: "int" = None
    err: "int" = None

    err = unzlocal_getByte(pzlib_filefunc_def,filestream,i)
    x = i

    if err==UNZ_OK:
        err = unzlocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<8

    if err==UNZ_OK:
        err = unzlocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<16

    if err==UNZ_OK:
        err = unzlocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<24

    if err==UNZ_OK:
        *pX = x
    else:
        *pX = 0
    return err


# My own strcmpi / strcasecmp
def strcmpcasenosensitive_internal(fileName1, fileName2) -> "local int":
    fileName1: "char" = None
fileName2: "char" = None
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        c1 = *(fileName1 += 1)
        c2 = *(fileName2 += 1)
        if (c1>='a') and (c1<='z'):
            c1 -= 0x20
        if (c2>='a') and (c2<='z'):
            c2 -= 0x20
        if c1=='\0':
            return ((c2=='\0') ? 0 : -1)
        if c2=='\0':
            return 1
        if c1<c2:
            return -1
        if c1>c2:
            return 1


# #ifdef  CASESENSITIVITYDEFAULT_NO
CASESENSITIVITYDEFAULTVALUE = 2
# #else
CASESENSITIVITYDEFAULTVALUE = 1
# #endif

# #ifndef STRCMPCASENOSENTIVEFUNCTION
STRCMPCASENOSENTIVEFUNCTION = strcmpcasenosensitive_internal
# #endif

#
# Compare two filename (fileName1,fileName2).
# If iCaseSenisivity = 1, comparision is case sensitivity (like strcmp)
# If iCaseSenisivity = 2, comparision is not case sensitivity (like strcmpi or strcasecmp)
# If iCaseSenisivity = 0, case sensitivity is defaut of your operating system
# (like 1 on Unix, 2 on Windows)
#
def unzStringFileNameCompare(fileName1, fileName2, iCaseSensitivity) -> "int ZEXPORT":
    fileName1: "char" = None
fileName2: "char" = None
iCaseSensitivity: "int" = None
    if iCaseSensitivity==0:
        iCaseSensitivity=CASESENSITIVITYDEFAULTVALUE

    if iCaseSensitivity==1:
        return strcmp(fileName1,fileName2)

    return STRCMPCASENOSENTIVEFUNCTION(fileName1,fileName2)

# #ifndef BUFREADCOMMENT
BUFREADCOMMENT = (0x400)
# #endif

#
# Locate the Central directory of a zipfile (at the end, just before the global comment)
def OF(filestream) -> "local uLong unzlocal_SearchCentralDir": ...

def unzlocal_SearchCentralDir(pzlib_filefunc_def, filestream) -> "local uLong":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
    buf: "char" = None
    uSizeFile: "uLong" = None
    uBackRead: "uLong" = None
    uMaxBack = 0xffff
    /* maximum size of global comment */
    uPosFound = 0

    if ZSEEK(*pzlib_filefunc_def,filestream,0,ZLIB_FILEFUNC_SEEK_END) != 0:
        return 0


    uSizeFile = ZTELL(*pzlib_filefunc_def,filestream)

    if uMaxBack>uSizeFile:
        uMaxBack = uSizeFile

    buf = ALLOC(BUFREADCOMMENT+4)
    if buf==None:
        return 0

    uBackRead = 4
    while uBackRead<uMaxBack:
        uLong uReadSize,uReadPos
        i: "int" = None
        if uBackRead+BUFREADCOMMENT>uMaxBack:
            uBackRead = uMaxBack
        else:
            uBackRead+=BUFREADCOMMENT
        uReadPos = uSizeFile-uBackRead

        uReadSize = ((BUFREADCOMMENT+4) < (uSizeFile-uReadPos)) ?
        (BUFREADCOMMENT+4) : (uSizeFile-uReadPos)
        if ZSEEK(*pzlib_filefunc_def,filestream,uReadPos,ZLIB_FILEFUNC_SEEK_SET)!=0:
            break

        if ZREAD(*pzlib_filefunc_def,filestream,buf,uReadSize)!=uReadSize:
            break

        while True:  # was: for(i=(int)uReadSize-3; (i--)>0;)  TODO(snake): figure out what this loop does
            if ((*(buf+i))==0x50) and ((*(buf+i+1))==0x4b) and ((*(buf+i+2))==0x05) and ((*(buf+i+3))==0x06):
                uPosFound = uReadPos+i
                break

        if uPosFound!=0:
            break
    TRYFREE(buf)
    return uPosFound

#
# Open a Zip file. path contain the full pathname (by example, on a Windows NT computer "c:\\test\\zlib114.zip" or on an Unix computer "zlib/zlib114.zip". If the zipfile cannot be opened (file doesn't exist or in not valid), the return value is NULL. Else, the return value is a unzFile Handle, usable with other function of this unzip package.
extern unzFile ZEXPORT unzOpen2 (path, pzlib_filefunc_def) const char *path; zlib_filefunc_def* pzlib_filefunc_def
#
# Translate date/time from Dos format to tm_unz (readable more easilty)
def unzlocal_DosDateToTmuDate(ulDosDate, ptm) -> "local void":
    ulDosDate: "uLong" = None
ptm: "tm_unz" = None
    uDate: "uLong" = None
    uDate = (ulDosDate>>16)
    ptm.tm_mday = (uDate&0x1f)
    ptm.tm_mon = ((((uDate)&0x1E0)/0x20)-1)
    ptm.tm_year = (((uDate&0x0FE00)/0x0200)+1980)

    ptm.tm_hour = ((ulDosDate &0xF800)/0x800)
    ptm.tm_min = ((ulDosDate&0x7E0)/0x20)
    ptm.tm_sec = (2*(ulDosDate&0x1f))

#
# Get Info about the current file in the zipfile, with internal only info
def OF(commentBufferSize) -> "local int unzlocal_GetCurrentFileInfoInternal": ...

def unzlocal_GetCurrentFileInfoInternal(file, pfile_info, pfile_info_internal, szFileName, fileNameBufferSize, extraField, extraFieldBufferSize, szComment, commentBufferSize) -> "local int":
    file: "unzFile" = None
pfile_info: "unz_file_info" = None
pfile_info_internal: "unz_file_info_internal" = None
szFileName: "char" = None
fileNameBufferSize: "uLong" = None
extraField: "void" = None
extraFieldBufferSize: "uLong" = None
szComment: "char" = None
commentBufferSize: "uLong" = None
    s: "unz_s" = None
    file_info: "unz_file_info" = None
    file_info_internal: "unz_file_info_internal" = None
    err = UNZ_OK
    uMagic: "uLong" = None
    lSeek = 0

    if file==None:
        return UNZ_PARAMERROR
    s=file
    if ZSEEK(s.z_filefunc, s.filestream, s.pos_in_central_dir+s.byte_before_the_zipfile, ZLIB_FILEFUNC_SEEK_SET)!=0:
        err=UNZ_ERRNO


    # we check the magic
    if err==UNZ_OK:
        if unzlocal_getLong(s.z_filefunc, s.filestream,uMagic) != UNZ_OK:
            err=UNZ_ERRNO
    elif uMagic!=0x02014b50:
        err=UNZ_BADZIPFILE

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.version) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.version_needed) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.flag) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.compression_method) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getLong(s.z_filefunc, s.filestream,file_info.dosDate) != UNZ_OK:
        err=UNZ_ERRNO

    unzlocal_DosDateToTmuDate(file_info.dosDate,file_info.tmu_date)

    if unzlocal_getLong(s.z_filefunc, s.filestream,file_info.crc) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getLong(s.z_filefunc, s.filestream,file_info.compressed_size) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getLong(s.z_filefunc, s.filestream,file_info.uncompressed_size) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.size_filename) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.size_file_extra) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.size_file_comment) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.disk_num_start) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,file_info.internal_fa) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getLong(s.z_filefunc, s.filestream,file_info.external_fa) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getLong(s.z_filefunc, s.filestream,file_info_internal.offset_curfile) != UNZ_OK:
        err=UNZ_ERRNO

    lSeek+=file_info.size_filename
    if (err==UNZ_OK) and (szFileName!=None):
        uSizeRead: "uLong" = None
        if file_info.size_filename<fileNameBufferSize:
            *(szFileName+file_info.size_filename)='\0'
            uSizeRead = file_info.size_filename
        else:
            uSizeRead = fileNameBufferSize

        if (file_info.size_filename>0) and (fileNameBufferSize>0):
            if ZREAD(s.z_filefunc, s.filestream,szFileName,uSizeRead)!=uSizeRead:
                err=UNZ_ERRNO
        lSeek -= uSizeRead


    if (err==UNZ_OK) and (extraField!=None):
        uSizeRead: "uLong" = None
        if file_info.size_file_extra<extraFieldBufferSize:
            uSizeRead = file_info.size_file_extra
        else:
            uSizeRead = extraFieldBufferSize

        if lSeek!=0:
            if ZSEEK(s.z_filefunc, s.filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)==0:
                lSeek=0
        else:
            err=UNZ_ERRNO
        if (file_info.size_file_extra>0) and (extraFieldBufferSize>0):
            if ZREAD(s.z_filefunc, s.filestream,extraField,uSizeRead)!=uSizeRead:
                err=UNZ_ERRNO
        lSeek += file_info.size_file_extra - uSizeRead
    else:
        lSeek+=file_info.size_file_extra


    if (err==UNZ_OK) and (szComment!=None):
        uSizeRead: "uLong" = None
        if file_info.size_file_comment<commentBufferSize:
            *(szComment+file_info.size_file_comment)='\0'
            uSizeRead = file_info.size_file_comment
        else:
            uSizeRead = commentBufferSize

        if lSeek!=0:
            if ZSEEK(s.z_filefunc, s.filestream,lSeek,ZLIB_FILEFUNC_SEEK_CUR)==0:
                lSeek=0
        else:
            err=UNZ_ERRNO
        if (file_info.size_file_comment>0) and (commentBufferSize>0):
            if ZREAD(s.z_filefunc, s.filestream,szComment,uSizeRead)!=uSizeRead:
                err=UNZ_ERRNO
        lSeek+=file_info.size_file_comment - uSizeRead
    else:
        lSeek+=file_info.size_file_comment

    if (err==UNZ_OK) and (pfile_info!=None):
        *pfile_info=file_info

    if (err==UNZ_OK) and (pfile_info_internal!=None):
        *pfile_info_internal=file_info_internal

    return err



#
# Write info about the ZipFile in the *pglobal_info structure.
# No preparation of the structure is needed
# return UNZ_OK if there is no problem.
def unzGetCurrentFileInfo(file, pfile_info, szFileName, fileNameBufferSize, extraField, extraFieldBufferSize, szComment, commentBufferSize) -> "int ZEXPORT":
    file: "unzFile" = None
pfile_info: "unz_file_info" = None
szFileName: "char" = None
fileNameBufferSize: "uLong" = None
extraField: "void" = None
extraFieldBufferSize: "uLong" = None
szComment: "char" = None
commentBufferSize: "uLong" = None
    return unzlocal_GetCurrentFileInfoInternal(file,pfile_info,None, szFileName,fileNameBufferSize, extraField,extraFieldBufferSize, szComment,commentBufferSize)

#
# Set the current file of the zipfile to the first file.
# return UNZ_OK if there is no problem
def unzGoToFirstFile(file) -> "int ZEXPORT":
    file: "unzFile" = None
    err = UNZ_OK
    s: "unz_s" = None
    if file==None:
        return UNZ_PARAMERROR
    s=file
    s.pos_in_central_dir=s.offset_central_dir
    s.num_file=0
    err=unzlocal_GetCurrentFileInfoInternal(file,s.cur_file_info, s.cur_file_info_internal, None,0,None,0,None,0)
    s.current_file_ok = (err == UNZ_OK)
    return err

#
# Set the current file of the zipfile to the next file.
# return UNZ_OK if there is no problem
# return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.
def unzGoToNextFile(file) -> "int ZEXPORT":
    file: "unzFile" = None
    s: "unz_s" = None
    err: "int" = None

    if file==None:
        return UNZ_PARAMERROR
    s=file
    if not s.current_file_ok:
        return UNZ_END_OF_LIST_OF_FILE
    if s.gi.number_entry != 0xffff:
        /* 2^16 files overflow hack */
    if s.num_file+1==s.gi.number_entry:
        return UNZ_END_OF_LIST_OF_FILE

    s.pos_in_central_dir += SIZECENTRALDIRITEM + s.cur_file_info.size_filename +
    s.cur_file_info.size_file_extra + s.cur_file_info.size_file_comment
    s.num_file += 1
    err = unzlocal_GetCurrentFileInfoInternal(file,s.cur_file_info, s.cur_file_info_internal, None,0,None,0,None,0)
    s.current_file_ok = (err == UNZ_OK)
    return err


#
# Try locate the file szFileName in the zipfile.
# For the iCaseSensitivity signification, see unzipStringFileNameCompare
#
# return value :
# UNZ_OK if the file is found. It becomes the current file.
# UNZ_END_OF_LIST_OF_FILE if the file is not found
def unzLocateFile(file, szFileName, iCaseSensitivity) -> "int ZEXPORT":
    file: "unzFile" = None
szFileName: "char" = None
iCaseSensitivity: "int" = None
    s: "unz_s" = None
    err: "int" = None

    # We remember the 'current' position in the file so that we can jump
    # back there if we fail.
    cur_file_infoSaved: "unz_file_info" = None
    cur_file_info_internalSaved: "unz_file_info_internal" = None
    num_fileSaved: "uLong" = None
    pos_in_central_dirSaved: "uLong" = None


    if file==None:
        return UNZ_PARAMERROR

    if strlen(szFileName)>=UNZ_MAXFILENAMEINZIP:
        return UNZ_PARAMERROR

    s=file
    if not s.current_file_ok:
        return UNZ_END_OF_LIST_OF_FILE

    # Save the current state
    num_fileSaved = s.num_file
    pos_in_central_dirSaved = s.pos_in_central_dir
    cur_file_infoSaved = s.cur_file_info
    cur_file_info_internalSaved = s.cur_file_info_internal

    err = unzGoToFirstFile(file)

    while err == UNZ_OK:
        szCurrentFileName = [None] * UNZ_MAXFILENAMEINZIP+1  # was char[UNZ_MAXFILENAMEINZIP+1]
        err = unzGetCurrentFileInfo(file,None, szCurrentFileName,len(szCurrentFileName)-1, None,0,None,0)
        if err == UNZ_OK:
            if unzStringFileNameCompare(szCurrentFileName, szFileName,iCaseSensitivity)==0:
                return UNZ_OK
            err = unzGoToNextFile(file)

    # We failed, so restore the state of the 'current file' to where we
    # were.
    s.num_file = num_fileSaved
    s.pos_in_central_dir = pos_in_central_dirSaved
    s.cur_file_info = cur_file_infoSaved
    s.cur_file_info_internal = cur_file_info_internalSaved
    return err


#
# ///////////////////////////////////////////
# // Contributed by Ryan Haksi (mailto://cryogen@infoserve.net)
# // I need random access
# //
# // Further optimization could be realized by adding an ability
# // to cache the directory in memory. The goal being a single
# // comprehensive file read to put the file I need in a memory.

#
# typedef struct unz_file_pos_s
# {
# uLong pos_in_zip_directory;   // offset in file
# uLong num_of_file;            // # of file
# } unz_file_pos;

def unzGetFilePos(file, file_pos) -> "int ZEXPORT":
    file: "unzFile" = None
file_pos: "unz_file_pos" = None
    s: "unz_s" = None

    if file==None or file_pos==None:
        return UNZ_PARAMERROR
    s=file
    if not s.current_file_ok:
        return UNZ_END_OF_LIST_OF_FILE

    file_pos.pos_in_zip_directory = s.pos_in_central_dir
    file_pos.num_of_file = s.num_file

    return UNZ_OK

def unzGoToFilePos(file, file_pos) -> "int ZEXPORT":
    file: "unzFile" = None
file_pos: "unz_file_pos" = None
    s: "unz_s" = None
    err: "int" = None

    if file==None or file_pos==None:
        return UNZ_PARAMERROR
    s=file

    # jump to the right spot
    s.pos_in_central_dir = file_pos.pos_in_zip_directory
    s.num_file = file_pos.num_of_file

    # set the current file
    err = unzlocal_GetCurrentFileInfoInternal(file,s.cur_file_info, s.cur_file_info_internal, None,0,None,0,None,0)
    # return results
    s.current_file_ok = (err == UNZ_OK)
    return err

#
# // Unzip Helper Functions - should be here?
# ///////////////////////////////////////////

#
# Read the local header of the current zipfile
# Check the coherency of the local header and info in the end of central
# directory about this file
# store in *piSizeVar the size of extra info in local header
# (filename and size of extra field data)
def unzlocal_CheckCurrentFileCoherencyHeader(s, piSizeVar, poffset_local_extrafield, psize_local_extrafield) -> "local int":
    s: "unz_s" = None
piSizeVar: "uInt" = None
poffset_local_extrafield: "uLong" = None
psize_local_extrafield: "uInt" = None
    uLong uMagic,uData,uFlags
    size_filename: "uLong" = None
    size_extra_field: "uLong" = None
    err = UNZ_OK

    *piSizeVar = 0
    *poffset_local_extrafield = 0
    *psize_local_extrafield = 0

    if ZSEEK(s.z_filefunc, s.filestream,s.cur_file_info_internal.offset_curfile + s.byte_before_the_zipfile,ZLIB_FILEFUNC_SEEK_SET)!=0:
        return UNZ_ERRNO


    if err==UNZ_OK:
        if unzlocal_getLong(s.z_filefunc, s.filestream,uMagic) != UNZ_OK:
            err=UNZ_ERRNO
    elif uMagic!=0x04034b50:
        err=UNZ_BADZIPFILE

    if unzlocal_getShort(s.z_filefunc, s.filestream,uData) != UNZ_OK:
        err=UNZ_ERRNO
    #
    # else if ((err==UNZ_OK) && (uData!=s->cur_file_info.wVersion))
    # err=UNZ_BADZIPFILE;
    if unzlocal_getShort(s.z_filefunc, s.filestream,uFlags) != UNZ_OK:
        err=UNZ_ERRNO

    if unzlocal_getShort(s.z_filefunc, s.filestream,uData) != UNZ_OK:
        err=UNZ_ERRNO
    elif (err==UNZ_OK) and (uData!=s.cur_file_info.compression_method):
        err=UNZ_BADZIPFILE

    if (err==UNZ_OK) and (s.cur_file_info.compression_method!=0) and (s.cur_file_info.compression_method!=Z_DEFLATED):
        err=UNZ_BADZIPFILE

    if unzlocal_getLong(s.z_filefunc, s.filestream,uData) != UNZ_OK:
        /* date/time */
    err=UNZ_ERRNO

    if unzlocal_getLong(s.z_filefunc, s.filestream,uData) != UNZ_OK:
        /* crc */
    err=UNZ_ERRNO
    elif (err==UNZ_OK) and (uData!=s.cur_file_info.crc) and ((uFlags & 8)==0):
        err=UNZ_BADZIPFILE

    if unzlocal_getLong(s.z_filefunc, s.filestream,uData) != UNZ_OK:
        /* size compr */
    err=UNZ_ERRNO
    elif (err==UNZ_OK) and (uData!=s.cur_file_info.compressed_size) and ((uFlags & 8)==0):
        err=UNZ_BADZIPFILE

    if unzlocal_getLong(s.z_filefunc, s.filestream,uData) != UNZ_OK:
        /* size uncompr */
    err=UNZ_ERRNO
    elif (err==UNZ_OK) and (uData!=s.cur_file_info.uncompressed_size) and ((uFlags & 8)==0):
        err=UNZ_BADZIPFILE


    if unzlocal_getShort(s.z_filefunc, s.filestream,size_filename) != UNZ_OK:
        err=UNZ_ERRNO
    elif (err==UNZ_OK) and (size_filename!=s.cur_file_info.size_filename):
        err=UNZ_BADZIPFILE

    *piSizeVar += size_filename

    if unzlocal_getShort(s.z_filefunc, s.filestream,size_extra_field) != UNZ_OK:
        err=UNZ_ERRNO
    *poffset_local_extrafield= s.cur_file_info_internal.offset_curfile +
    SIZEZIPLOCALHEADER + size_filename
    *psize_local_extrafield = size_extra_field

    *piSizeVar += size_extra_field

    return err

#
# Open for reading data the current file in the zipfile.
# If there is no error and the file is opened, the return value is UNZ_OK.
def unzOpenCurrentFile3(file, method, level, raw, password) -> "int ZEXPORT":
    file: "unzFile" = None
method: "int" = None
level: "int" = None
raw: "int" = None
password: "char" = None
    err = UNZ_OK
    iSizeVar: "uInt" = None
    s: "unz_s" = None
    pfile_in_zip_read_info: "file_in_zip_read_info_s" = None
    offset_local_extrafield: "uLong" = None
    /* offset of the local extra field */
    size_local_extrafield: "uInt" = None
    /* size of the local extra field */
    # #ifndef NOUNCRYPT
    source = [None] * 12  # was char[12]
    # #else
    if password != None:
        return UNZ_PARAMERROR
    # #endif

    if file==None:
        return UNZ_PARAMERROR
    s=file
    if not s.current_file_ok:
        return UNZ_PARAMERROR

    if s.pfile_in_zip_read != None:
        unzCloseCurrentFile(file)

    if unzlocal_CheckCurrentFileCoherencyHeader(s,iSizeVar, offset_local_extrafield,size_local_extrafield)!=UNZ_OK:
        return UNZ_BADZIPFILE

    pfile_in_zip_read_info = (file_in_zip_read_info_s*)
    ALLOC(len(file_in_zip_read_info_s))
    if pfile_in_zip_read_info==None:
        return UNZ_INTERNALERROR

    pfile_in_zip_read_info.read_buffer=ALLOC(UNZ_BUFSIZE)
    pfile_in_zip_read_info.offset_local_extrafield = offset_local_extrafield
    pfile_in_zip_read_info.size_local_extrafield = size_local_extrafield
    pfile_in_zip_read_info.pos_local_extrafield=0
    pfile_in_zip_read_info.raw=raw

    if pfile_in_zip_read_info.read_buffer==None:
        TRYFREE(pfile_in_zip_read_info)
        return UNZ_INTERNALERROR

    pfile_in_zip_read_info.stream_initialised=0

    if method!=None:
        *method = s.cur_file_info.compression_method

    if level!=None:
        *level = 6
        match s.cur_file_info.flag & 0x06:
            case 6:
                *level = 1
                break
            case 4:
                *level = 2
                break
            case 2:
                *level = 9
                break

    if (s.cur_file_info.compression_method!=0) and (s.cur_file_info.compression_method!=Z_DEFLATED):
        err=UNZ_BADZIPFILE

    pfile_in_zip_read_info.crc32_wait=s.cur_file_info.crc
    pfile_in_zip_read_info.crc32=0
    pfile_in_zip_read_info.compression_method =
    s.cur_file_info.compression_method
    pfile_in_zip_read_info.filestream=s.filestream
    pfile_in_zip_read_info.z_filefunc=s.z_filefunc
    pfile_in_zip_read_info.byte_before_the_zipfile=s.byte_before_the_zipfile

    pfile_in_zip_read_info.stream.total_out = 0

    if (s.cur_file_info.compression_method==Z_DEFLATED) and (not raw):
        pfile_in_zip_read_info.stream.zalloc = (alloc_func)0
        pfile_in_zip_read_info.stream.zfree = (free_func)0
        pfile_in_zip_read_info.stream.opaque = (voidpf)0
        pfile_in_zip_read_info.stream.next_in = (voidpf)0
        pfile_in_zip_read_info.stream.avail_in = 0

        err=inflateInit2(pfile_in_zip_read_info.stream, -MAX_WBITS)
        if err == Z_OK:
            pfile_in_zip_read_info.stream_initialised=1
        else:
            TRYFREE(pfile_in_zip_read_info)
            return err
        # windowBits is passed < 0 to tell that there is no zlib header.
        # Note that in this case inflate *requires* an extra "dummy" byte
        # after the compressed stream in order to complete decompression and
        # return Z_STREAM_END.
        # In unzip, i don't wait absolutely Z_STREAM_END because I known the
        # size of both compressed and uncompressed data
    pfile_in_zip_read_info.rest_read_compressed =
    s.cur_file_info.compressed_size
    pfile_in_zip_read_info.rest_read_uncompressed =
    s.cur_file_info.uncompressed_size


    pfile_in_zip_read_info.pos_in_zipfile =
    s.cur_file_info_internal.offset_curfile + SIZEZIPLOCALHEADER +
    iSizeVar

    pfile_in_zip_read_info.stream.avail_in = (uInt)0

    s.pfile_in_zip_read = pfile_in_zip_read_info

    # #ifndef NOUNCRYPT
    if password != None:
        i: "int" = None
        s.pcrc_32_tab = get_crc_table()
        init_keys(password,s.keys,s.pcrc_32_tab)
        if ZSEEK(s.z_filefunc, s.filestream, s.pfile_in_zip_read.pos_in_zipfile + s.pfile_in_zip_read.byte_before_the_zipfile, SEEK_SET)!=0:
            return UNZ_INTERNALERROR
        if ZREAD(s.z_filefunc, s.filestream,source, 12)<12:
            return UNZ_INTERNALERROR

        for i in range(0, 12):
            zdecode(s.keys,s.pcrc_32_tab,source[i])

        s.pfile_in_zip_read.pos_in_zipfile+=12
        s.encrypted=1
    # #endif


    return UNZ_OK

def unzOpenCurrentFile(file) -> "int ZEXPORT":
    file: "unzFile" = None
    return unzOpenCurrentFile3(file, None, None, 0, None)

def unzOpenCurrentFilePassword(file, password) -> "int ZEXPORT":
    file: "unzFile" = None
password: "char" = None
    return unzOpenCurrentFile3(file, None, None, 0, password)

def unzOpenCurrentFile2(file, method, level, raw) -> "int ZEXPORT":
    file: "unzFile" = None
method: "int" = None
level: "int" = None
raw: "int" = None
    return unzOpenCurrentFile3(file, method, level, raw, None)

#
# Read bytes from the current file.
# buf contain buffer where data must be copied
# len the size of buf.
#
# return the number of byte copied if somes bytes are copied
# return 0 if the end of file was reached
# return <0 with error code if there is an error
# (UNZ_ERRNO for IO error, or zLib error for uncompress error)
def unzReadCurrentFile(file, buf, len) -> "int ZEXPORT":
    file: "unzFile" = None
buf: "voidp" = None
len: "unsigned" = None
    err = UNZ_OK
    iRead = 0
    s: "unz_s" = None
    pfile_in_zip_read_info: "file_in_zip_read_info_s" = None
    if file==None:
        return UNZ_PARAMERROR
    s=file
    pfile_in_zip_read_info=s.pfile_in_zip_read

    if pfile_in_zip_read_info==None:
        return UNZ_PARAMERROR


    if (pfile_in_zip_read_info.read_buffer == None):
        return UNZ_END_OF_LIST_OF_FILE
    if len==0:
        return 0

    pfile_in_zip_read_info.stream.next_out = buf

    pfile_in_zip_read_info.stream.avail_out = len

    if (len>pfile_in_zip_read_info.rest_read_uncompressed) and (not (pfile_in_zip_read_info.raw)):
        pfile_in_zip_read_info.stream.avail_out =
    pfile_in_zip_read_info.rest_read_uncompressed

    if (len>pfile_in_zip_read_info.rest_read_compressed+ pfile_in_zip_read_info.stream.avail_in) and (pfile_in_zip_read_info.raw):
        pfile_in_zip_read_info.stream.avail_out =
    pfile_in_zip_read_info.rest_read_compressed+
    pfile_in_zip_read_info.stream.avail_in

    while pfile_in_zip_read_info.stream.avail_out>0:
        if (pfile_in_zip_read_info.stream.avail_in==0) and (pfile_in_zip_read_info.rest_read_compressed>0):
            uReadThis = UNZ_BUFSIZE
            if pfile_in_zip_read_info.rest_read_compressed<uReadThis:
                uReadThis = pfile_in_zip_read_info.rest_read_compressed
            if uReadThis == 0:
                return UNZ_EOF
            if ZSEEK(pfile_in_zip_read_info.z_filefunc, pfile_in_zip_read_info.filestream, pfile_in_zip_read_info.pos_in_zipfile + pfile_in_zip_read_info.byte_before_the_zipfile, ZLIB_FILEFUNC_SEEK_SET)!=0:
                return UNZ_ERRNO
            if ZREAD(pfile_in_zip_read_info.z_filefunc, pfile_in_zip_read_info.filestream, pfile_in_zip_read_info.read_buffer, uReadThis)!=uReadThis:
                return UNZ_ERRNO


            # #ifndef NOUNCRYPT
            if s.encrypted:
                i: "uInt" = None
                for i in range(0, uReadThis):
                    pfile_in_zip_read_info.read_buffer[i] =
                zdecode(s.keys,s.pcrc_32_tab, pfile_in_zip_read_info.read_buffer[i])
            # #endif


            pfile_in_zip_read_info.pos_in_zipfile += uReadThis

            pfile_in_zip_read_info.rest_read_compressed-=uReadThis

            pfile_in_zip_read_info.stream.next_in =
            pfile_in_zip_read_info.read_buffer
            pfile_in_zip_read_info.stream.avail_in = uReadThis

        if (pfile_in_zip_read_info.compression_method==0) or (pfile_in_zip_read_info.raw):
            uInt uDoCopy,i

            if (pfile_in_zip_read_info.stream.avail_in == 0) and (pfile_in_zip_read_info.rest_read_compressed == 0):
                return (iRead==0) ? UNZ_EOF : iRead

            if pfile_in_zip_read_info.stream.avail_out < pfile_in_zip_read_info.stream.avail_in:
                uDoCopy = pfile_in_zip_read_info.stream.avail_out
            else:
                uDoCopy = pfile_in_zip_read_info.stream.avail_in

            for i in range(0, uDoCopy):
                *(pfile_in_zip_read_info.stream.next_out+i) =
            *(pfile_in_zip_read_info.stream.next_in+i)

            pfile_in_zip_read_info.crc32 = crc32(pfile_in_zip_read_info.crc32, pfile_in_zip_read_info.stream.next_out, uDoCopy)
            pfile_in_zip_read_info.rest_read_uncompressed-=uDoCopy
            pfile_in_zip_read_info.stream.avail_in -= uDoCopy
            pfile_in_zip_read_info.stream.avail_out -= uDoCopy
            pfile_in_zip_read_info.stream.next_out += uDoCopy
            pfile_in_zip_read_info.stream.next_in += uDoCopy
            pfile_in_zip_read_info.stream.total_out += uDoCopy
            iRead += uDoCopy
        else:
            uLong uTotalOutBefore,uTotalOutAfter
            bufBefore: "Bytef" = None
            uOutThis: "uLong" = None
            flush = Z_SYNC_FLUSH

            uTotalOutBefore = pfile_in_zip_read_info.stream.total_out
            bufBefore = pfile_in_zip_read_info.stream.next_out

            #
            # if ((pfile_in_zip_read_info->rest_read_uncompressed == pfile_in_zip_read_info->stream.avail_out) && (pfile_in_zip_read_info->rest_read_compressed == 0))
            # flush = Z_FINISH;
            err=inflate(pfile_in_zip_read_info.stream,flush)

            if (err>=0) and (pfile_in_zip_read_info.stream.msg!=None):
                err = Z_DATA_ERROR

            uTotalOutAfter = pfile_in_zip_read_info.stream.total_out
            uOutThis = uTotalOutAfter-uTotalOutBefore

            pfile_in_zip_read_info.crc32 =
            crc32(pfile_in_zip_read_info.crc32,bufBefore, (uOutThis))

            pfile_in_zip_read_info.rest_read_uncompressed -=
            uOutThis

            iRead += (uTotalOutAfter - uTotalOutBefore)

            if err==Z_STREAM_END:
                return (iRead==0) ? UNZ_EOF : iRead
            if err!=Z_OK:
                break

    if err==Z_OK:
        return iRead
    return err


#
# Give the current position in uncompressed data
def unztell(file) -> "z_off_t ZEXPORT":
    file: "unzFile" = None
    s: "unz_s" = None
    pfile_in_zip_read_info: "file_in_zip_read_info_s" = None
    if file==None:
        return UNZ_PARAMERROR
    s=file
    pfile_in_zip_read_info=s.pfile_in_zip_read

    if pfile_in_zip_read_info==None:
        return UNZ_PARAMERROR

    return pfile_in_zip_read_info.stream.total_out


#
# return 1 if the end of file was reached, 0 elsewhere
def unzeof(file) -> "int ZEXPORT":
    file: "unzFile" = None
    s: "unz_s" = None
    pfile_in_zip_read_info: "file_in_zip_read_info_s" = None
    if file==None:
        return UNZ_PARAMERROR
    s=file
    pfile_in_zip_read_info=s.pfile_in_zip_read

    if pfile_in_zip_read_info==None:
        return UNZ_PARAMERROR

    if pfile_in_zip_read_info.rest_read_uncompressed == 0:
        return 1
    else:
        return 0



#
# Read extra field from the current file (opened by unzOpenCurrentFile)
# This is the local-header version of the extra field (sometimes, there is more info in the local-header version than in the central-header)
#
# if buf==NULL, it return the size of the local extra field that can be read
#
# if buf!=NULL, len is the size of the buffer, the extra header is copied in
# buf.
# the return value is the number of bytes copied in buf, or (if <0)
# the error code
def unzGetLocalExtrafield(file, buf, len) -> "int ZEXPORT":
    file: "unzFile" = None
buf: "voidp" = None
len: "unsigned" = None
    s: "unz_s" = None
    pfile_in_zip_read_info: "file_in_zip_read_info_s" = None
    read_now: "uInt" = None
    size_to_read: "uLong" = None

    if file==None:
        return UNZ_PARAMERROR
    s=file
    pfile_in_zip_read_info=s.pfile_in_zip_read

    if pfile_in_zip_read_info==None:
        return UNZ_PARAMERROR

    size_to_read = (pfile_in_zip_read_info.size_local_extrafield - pfile_in_zip_read_info.pos_local_extrafield)

    if buf==None:
        return size_to_read

    if len>size_to_read:
        read_now = size_to_read
    else:
        read_now = len

    if read_now==0:
        return 0

    if ZSEEK(pfile_in_zip_read_info.z_filefunc, pfile_in_zip_read_info.filestream, pfile_in_zip_read_info.offset_local_extrafield + pfile_in_zip_read_info.pos_local_extrafield, ZLIB_FILEFUNC_SEEK_SET)!=0:
        return UNZ_ERRNO

    if ZREAD(pfile_in_zip_read_info.z_filefunc, pfile_in_zip_read_info.filestream, buf,read_now)!=read_now:
        return UNZ_ERRNO

    return read_now

#
# Close the file in zip opened with unzipOpenCurrentFile
# Return UNZ_CRCERROR if all the file was read but the CRC is not good
def unzCloseCurrentFile(file) -> "int ZEXPORT":
    file: "unzFile" = None
    err = UNZ_OK

    s: "unz_s" = None
    pfile_in_zip_read_info: "file_in_zip_read_info_s" = None
    if file==None:
        return UNZ_PARAMERROR
    s=file
    pfile_in_zip_read_info=s.pfile_in_zip_read

    if pfile_in_zip_read_info==None:
        return UNZ_PARAMERROR


    if (pfile_in_zip_read_info.rest_read_uncompressed == 0) and (not pfile_in_zip_read_info.raw):
        if pfile_in_zip_read_info.crc32 != pfile_in_zip_read_info.crc32_wait:
            err=UNZ_CRCERROR


    TRYFREE(pfile_in_zip_read_info.read_buffer)
    pfile_in_zip_read_info.read_buffer = None
    if pfile_in_zip_read_info.stream_initialised:
        inflateEnd(pfile_in_zip_read_info.stream)

    pfile_in_zip_read_info.stream_initialised = 0
    TRYFREE(pfile_in_zip_read_info)

    s.pfile_in_zip_read=None

    return err


#
# Get the global comment string of the ZipFile, in the szComment buffer.
# uSizeBuf is the size of the szComment buffer.
# return the number of byte copied or an error code <0
def unzGetGlobalComment(file, szComment, uSizeBuf) -> "int ZEXPORT":
    file: "unzFile" = None
szComment: "char" = None
uSizeBuf: "uLong" = None
    err = UNZ_OK
    s: "unz_s" = None
    uReadThis: "uLong" = None
    if file==None:
        return UNZ_PARAMERROR
    s=file

    uReadThis = uSizeBuf
    if uReadThis>s.gi.size_comment:
        uReadThis = s.gi.size_comment

    if ZSEEK(s.z_filefunc,s.filestream,s.central_pos+22,ZLIB_FILEFUNC_SEEK_SET)!=0:
        return UNZ_ERRNO

    if uReadThis>0:
        *szComment='\0'
        if ZREAD(s.z_filefunc,s.filestream,szComment,uReadThis)!=uReadThis:
            return UNZ_ERRNO

    if (szComment != None) and (uSizeBuf > s.gi.size_comment):
        *(szComment+s.gi.size_comment)='\0'
    return uReadThis

# Additions by RX '2004
def unzGetOffset(file) -> "uLong ZEXPORT":
    file: "unzFile" = None
    s: "unz_s" = None

    if file==None:
        return UNZ_PARAMERROR
    s=file
    if not s.current_file_ok:
        return 0
    if s.gi.number_entry != 0 and s.gi.number_entry != 0xffff:
        if s.num_file==s.gi.number_entry:
            return 0
    return s.pos_in_central_dir

def unzSetOffset(file, pos) -> "int ZEXPORT":
    file: "unzFile" = None
pos: "uLong" = None
    s: "unz_s" = None
    err: "int" = None

    if file==None:
        return UNZ_PARAMERROR
    s=file

    s.pos_in_central_dir = pos
    s.num_file = s.gi.number_entry
    /* hack */
    err = unzlocal_GetCurrentFileInfoInternal(file,s.cur_file_info, s.cur_file_info_internal, None,0,None,0,None,0)
    s.current_file_ok = (err == UNZ_OK)
    return err
