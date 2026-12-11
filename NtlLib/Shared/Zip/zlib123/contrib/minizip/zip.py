# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/zip.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/zip.c` (1220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zip.c -- IO on .zip files using zlib
# Version 1.01e, February 12th, 2005
#
# 27 Dec 2004 Rolf Kalbermatter
# Modification to zipOpen2 to support globalComment retrieval.
#
# Copyright (C) 1998-2005 Gilles Vollant
#
# Read zip.h for more info


import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import time  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)
from zip import *  # noqa: F403 (it is fine)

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

# #ifndef VERSIONMADEBY
VERSIONMADEBY = (0x0) /* platform depedent */
# #endif

# #ifndef Z_BUFSIZE
Z_BUFSIZE = (16384)
# #endif

# #ifndef Z_MAXFILENAMEINZIP
Z_MAXFILENAMEINZIP = (256)
# #endif

# #ifndef ALLOC
ALLOC = lambda size: (malloc(size))
# #endif
# #ifndef TRYFREE
TRYFREE = lambda p: {if free(p);}
# #endif

#
# #define SIZECENTRALDIRITEM (0x2e)
# #define SIZEZIPLOCALHEADER (0x1e)

# I've found an old Unix (a SunOS 4.1.3_U1) without all SEEK_* defined....

# #ifndef SEEK_CUR
SEEK_CUR = 1
# #endif

# #ifndef SEEK_END
SEEK_END = 2
# #endif

# #ifndef SEEK_SET
SEEK_SET = 0
# #endif

# #ifndef DEF_MEM_LEVEL
# #if MAX_MEM_LEVEL >= 8
DEF_MEM_LEVEL = 8
# #else
DEF_MEM_LEVEL = MAX_MEM_LEVEL
# #endif
# #endif
const char zip_copyright[] =
" zip 1.01 Copyright 1998-2004 Gilles Vollant - http://www.winimage.com/zLibDll"


SIZEDATA_INDATABLOCK = (4096-(4*4))

LOCALHEADERMAGIC = (0x04034b50)
CENTRALHEADERMAGIC = (0x02014b50)
ENDHEADERMAGIC = (0x06054b50)

FLAG_LOCALHEADER_OFFSET = (0x06)
CRC_LOCALHEADER_OFFSET = (0x0e)

SIZECENTRALHEADER = (0x2e) /* 46 */

@dataclass  # was a struct
class linkedlist_datablock_internal_s:
    struct linkedlist_datablock_internal_s* next_datablock
    self.avail_in_this_block: "uLong" = None
    self.filled_in_this_block: "uLong" = None
    self.unused: "uLong" = None
    /* for future use and alignement */
    self.data = [None] * SIZEDATA_INDATABLOCK  # was char[SIZEDATA_INDATABLOCK]

@dataclass  # was a struct
class linkedlist_data_s:
    self.first_block: "linkedlist_datablock_internal" = None
    self.last_block: "linkedlist_datablock_internal" = None


# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    stream: "z_stream" = None
    /* zLib stream structure for inflate */
    stream_initialised: "int" = None
    /* 1 is stream is initialised */
    pos_in_buffered_data: "uInt" = None
    /* last written byte in buffered_data */

    pos_local_header: "uLong" = None
    /* offset of the local header of the file
    currenty writing */
    central_header: "char" = None
    /* central header data for the current file */
    size_centralheader: "uLong" = None
    /* size of the central header for cur file */
    flag: "uLong" = None
    /* flag of the file currently writing */

    method: "int" = None
    /* compression method of file currenty wr.*/
    raw: "int" = None
    /* 1 for directly writing raw data */
    buffered_data = [None] * Z_BUFSIZE  # was Byte[Z_BUFSIZE]
    /* buffer contain compressed data to be writ*/
    dosDate: "uLong" = None
    crc32: "uLong" = None
    encrypt: "int" = None
    # #ifndef NOCRYPT
    keys = [None] * 3  # was long[3]
    /* keys defining the pseudo-random sequence */
    pcrc_32_tab: "long" = None
    crypt_header_size: "int" = None
    # #endif

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    z_filefunc: "zlib_filefunc_def" = None
    filestream: "voidpf" = None
    /* io structore of the zipfile */
    central_dir: "linkedlist_data" = None
    /* datablock with central dir in construction*/
    in_opened_file_inzip: "int" = None
    /* 1 if a file in the zip is currently writ.*/
    ci: "curfile_info" = None
    /* info on the file curretly writing */

    begin_pos: "uLong" = None
    /* position of the beginning of the zipfile */
    add_position_when_writting_offset: "uLong" = None
    number_entry: "uLong" = None
    # #ifndef NO_ADDFILEINEXISTINGZIP
    globalcomment: "char" = None
    # #endif



# #ifndef NOCRYPT
INCLUDECRYPTINGCODE_IFCRYPTALLOWED = True
from crypt import *  # noqa: F403 (it is fine)
# #endif

def allocate_new_datablock() -> "local linkedlist_datablock_internal":
    ldi: "linkedlist_datablock_internal" = None
    ldi = (linkedlist_datablock_internal*)
    ALLOC(len(linkedlist_datablock_internal))
    if ldi!=None:
        ldi.next_datablock = None
        ldi.filled_in_this_block = 0
        ldi.avail_in_this_block = SIZEDATA_INDATABLOCK
    return ldi

def free_datablock(ldi) -> "local void":
    ldi: "linkedlist_datablock_internal" = None
    while ldi!=None:
        ldinext = ldi.next_datablock
        TRYFREE(ldi)
        ldi = ldinext

def init_linkedlist(ll) -> "local void":
    ll: "linkedlist_data" = None
    ll.first_block = ll.last_block = None

def free_linkedlist(ll) -> "local void":
    ll: "linkedlist_data" = None
    free_datablock(ll.first_block)
    ll.first_block = ll.last_block = None


def add_data_in_datablock(ll, buf, len) -> "local int":
    ll: "linkedlist_data" = None
buf: "void" = None
len: "uLong" = None
    ldi: "linkedlist_datablock_internal" = None
    from_copy: "char" = None

    if ll==None:
        return ZIP_INTERNALERROR

    if ll.last_block == None:
        ll.first_block = ll.last_block = allocate_new_datablock()
        if ll.first_block == None:
            return ZIP_INTERNALERROR

    ldi = ll.last_block
    from_copy = buf

    while len>0:
        copy_this: "uInt" = None
        i: "uInt" = None
        to_copy: "char" = None

        if ldi.avail_in_this_block==0:
            ldi.next_datablock = allocate_new_datablock()
            if ldi.next_datablock == None:
                return ZIP_INTERNALERROR
            ldi = ldi.next_datablock
            ll.last_block = ldi

        if ldi.avail_in_this_block < len:
            copy_this = ldi.avail_in_this_block
        else:
            copy_this = len

        to_copy = &(ldi.data[ldi.filled_in_this_block])

        for i in range(0, copy_this):
            *(to_copy+i)=*(from_copy+i)

        ldi.filled_in_this_block += copy_this
        ldi.avail_in_this_block -= copy_this
        from_copy += copy_this
        len -= copy_this
    return ZIP_OK



# 

# #ifndef NO_ADDFILEINEXISTINGZIP
# ===========================================================================
# Inputs a long in LSB order to the given file
# nbByte == 1, 2 or 4 (byte, short or long)

def OF(nbByte) -> "local int ziplocal_putValue": ...
def ziplocal_putValue(pzlib_filefunc_def, filestream, x, nbByte) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
x: "uLong" = None
nbByte: "int" = None
    buf = [None] * 4  # was char[4]
    n: "int" = None
    for n in range(0, nbByte):
        buf[n] = (x & 0xff)
        x >>= 8
    if x != 0:
        { /* data overflow - hack for ZIP64 (X Roche) */
    for n in range(0, nbByte):
        buf[n] = 0xff

if ZWRITE(*pzlib_filefunc_def,filestream,buf,nbByte)!=nbByte:
    return ZIP_ERRNO
else:
    return ZIP_OK

def OF(nbByte) -> "local void ziplocal_putValue_inmemory": ...
def ziplocal_putValue_inmemory(dest, x, nbByte) -> "local void":
    dest: "void" = None
x: "uLong" = None
nbByte: "int" = None
    buf = dest
    n: "int" = None
    for n in range(0, nbByte):
        buf[n] = (x & 0xff)
        x >>= 8

    if x != 0:
        { /* data overflow - hack for ZIP64 */
    for n in range(0, nbByte):
        buf[n] = 0xff

# 


def ziplocal_TmzDateToDosDate(ptm, dosDate) -> "local uLong":
    ptm: "tm_zip" = None
dosDate: "uLong" = None
    year = ptm.tm_year
    if year>1980:
        year-=1980
    elif year>80:
        year-=80
    return
    (((ptm.tm_mday) + (32 * (ptm.tm_mon+1)) + (512 * year)) << 16) |
    ((ptm.tm_sec/2) + (32* ptm.tm_min) + (2048 * ptm.tm_hour))


# 

def OF(pi) -> "local int ziplocal_getByte": ...

def ziplocal_getByte(pzlib_filefunc_def, filestream, pi) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
pi: "int" = None
    c: "char" = None
    err = ZREAD(*pzlib_filefunc_def,filestream,c,1)
    if err==1:
        *pi = c
        return ZIP_OK
    else:
        if ZERROR(*pzlib_filefunc_def,filestream):
            return ZIP_ERRNO
        else:
            return ZIP_EOF


# ===========================================================================
# Reads a long in LSB order from the given gz_stream. Sets
def OF(pX) -> "local int ziplocal_getShort": ...

def ziplocal_getShort(pzlib_filefunc_def, filestream, pX) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
pX: "uLong" = None
    x: "uLong" = None
    i: "int" = None
    err: "int" = None

    err = ziplocal_getByte(pzlib_filefunc_def,filestream,i)
    x = i

    if err==ZIP_OK:
        err = ziplocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<8

    if err==ZIP_OK:
        *pX = x
    else:
        *pX = 0
    return err

def OF(pX) -> "local int ziplocal_getLong": ...

def ziplocal_getLong(pzlib_filefunc_def, filestream, pX) -> "local int":
    pzlib_filefunc_def: "zlib_filefunc_def" = None
filestream: "voidpf" = None
pX: "uLong" = None
    x: "uLong" = None
    i: "int" = None
    err: "int" = None

    err = ziplocal_getByte(pzlib_filefunc_def,filestream,i)
    x = i

    if err==ZIP_OK:
        err = ziplocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<8

    if err==ZIP_OK:
        err = ziplocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<16

    if err==ZIP_OK:
        err = ziplocal_getByte(pzlib_filefunc_def,filestream,i)
    x += (i)<<24

    if err==ZIP_OK:
        *pX = x
    else:
        *pX = 0
    return err

# #ifndef BUFREADCOMMENT
BUFREADCOMMENT = (0x400)
# #endif
#
# Locate the Central directory of a zipfile (at the end, just before the global comment)
def OF(filestream) -> "local uLong ziplocal_SearchCentralDir": ...

def ziplocal_SearchCentralDir(pzlib_filefunc_def, filestream) -> "local uLong":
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
# #endif /* !NO_ADDFILEINEXISTINGZIP*/

# 
def zipOpen2(pathname, append, globalcomment, pzlib_filefunc_def) -> "zipFile ZEXPORT":
    pathname: "char" = None
append: "int" = None
globalcomment: "zipcharpc" = None
pzlib_filefunc_def: "zlib_filefunc_def" = None
    ziinit: "zip_internal" = None
    zi: "zip_internal" = None
    err = ZIP_OK


    if pzlib_filefunc_def==None:
        fill_fopen_filefunc(ziinit.z_filefunc)
    else:
        ziinit.z_filefunc = *pzlib_filefunc_def

    ziinit.filestream = (*(ziinit.z_filefunc.zopen_file))
    (ziinit.z_filefunc.opaque, pathname, (append == APPEND_STATUS_CREATE) ? (ZLIB_FILEFUNC_MODE_READ | ZLIB_FILEFUNC_MODE_WRITE | ZLIB_FILEFUNC_MODE_CREATE) : (ZLIB_FILEFUNC_MODE_READ | ZLIB_FILEFUNC_MODE_WRITE | ZLIB_FILEFUNC_MODE_EXISTING))

    if ziinit.filestream == None:
        return None
    ziinit.begin_pos = ZTELL(ziinit.z_filefunc,ziinit.filestream)
    ziinit.in_opened_file_inzip = 0
    ziinit.ci.stream_initialised = 0
    ziinit.number_entry = 0
    ziinit.add_position_when_writting_offset = 0
    init_linkedlist(&(ziinit.central_dir))


    zi = ALLOC(len(zip_internal))
    if zi==None:
        ZCLOSE(ziinit.z_filefunc,ziinit.filestream)
        return None

    # now we add file in a zipfile
    # #ifndef NO_ADDFILEINEXISTINGZIP
    ziinit.globalcomment = None
    if append == APPEND_STATUS_ADDINZIP:
        uLong byte_before_the_zipfile;/* byte before the zipfile, (>0 for sfx)*/

        size_central_dir: "uLong" = None
        /* size of the central directory */
        offset_central_dir: "uLong" = None
        /* offset of start of central directory */
        uLong central_pos,uL

        number_disk: "uLong" = None
        /* number of the current dist, used for
        spaning ZIP, unsupported, always 0*/
        number_disk_with_CD: "uLong" = None
        /* number the the disk with central dir, used
        for spaning ZIP, unsupported, always 0*/
        number_entry: "uLong" = None
        number_entry_CD: "uLong" = None
        /* total number of entries in
        the central dir
        (same than number_entry on nospan) */
        size_comment: "uLong" = None

        central_pos = ziplocal_SearchCentralDir(ziinit.z_filefunc,ziinit.filestream)
        if central_pos==0:
            err=ZIP_ERRNO

        if ZSEEK(ziinit.z_filefunc, ziinit.filestream, central_pos,ZLIB_FILEFUNC_SEEK_SET)!=0:
            err=ZIP_ERRNO

        # the signature, already checked
        if ziplocal_getLong(ziinit.z_filefunc, ziinit.filestream,uL)!=ZIP_OK:
            err=ZIP_ERRNO

        # number of this disk
        if ziplocal_getShort(ziinit.z_filefunc, ziinit.filestream,number_disk)!=ZIP_OK:
            err=ZIP_ERRNO

        # number of the disk with the start of the central directory
        if ziplocal_getShort(ziinit.z_filefunc, ziinit.filestream,number_disk_with_CD)!=ZIP_OK:
            err=ZIP_ERRNO

        # total number of entries in the central dir on this disk
        if ziplocal_getShort(ziinit.z_filefunc, ziinit.filestream,number_entry)!=ZIP_OK:
            err=ZIP_ERRNO

        # total number of entries in the central dir
        if ziplocal_getShort(ziinit.z_filefunc, ziinit.filestream,number_entry_CD)!=ZIP_OK:
            err=ZIP_ERRNO

        if (number_entry_CD!=number_entry) or (number_disk_with_CD!=0) or (number_disk!=0):
            err=ZIP_BADZIPFILE

        # size of the central directory
        if ziplocal_getLong(ziinit.z_filefunc, ziinit.filestream,size_central_dir)!=ZIP_OK:
            err=ZIP_ERRNO

        # offset of start of central directory with respect to the
        # starting disk number
        if ziplocal_getLong(ziinit.z_filefunc, ziinit.filestream,offset_central_dir)!=ZIP_OK:
            err=ZIP_ERRNO

        # zipfile global comment length
        if ziplocal_getShort(ziinit.z_filefunc, ziinit.filestream,size_comment)!=ZIP_OK:
            err=ZIP_ERRNO

        if (central_pos<offset_central_dir+size_central_dir) and (err==ZIP_OK):
            err=ZIP_BADZIPFILE

        if err!=ZIP_OK:
            ZCLOSE(ziinit.z_filefunc, ziinit.filestream)
            return None

        if size_comment>0:
            ziinit.globalcomment = ALLOC(size_comment+1)
            if ziinit.globalcomment:
                size_comment = ZREAD(ziinit.z_filefunc, ziinit.filestream,ziinit.globalcomment,size_comment)
                ziinit.globalcomment[size_comment]=0

        byte_before_the_zipfile = central_pos -
        (offset_central_dir+size_central_dir)
        ziinit.add_position_when_writting_offset = byte_before_the_zipfile

            size_central_dir_to_read = size_central_dir
            buf_size = SIZEDATA_INDATABLOCK
            buf_read = ALLOC(buf_size)
            if ZSEEK(ziinit.z_filefunc, ziinit.filestream, offset_central_dir + byte_before_the_zipfile, ZLIB_FILEFUNC_SEEK_SET) != 0:
                err=ZIP_ERRNO

            while (size_central_dir_to_read>0) and (err==ZIP_OK):
                read_this = SIZEDATA_INDATABLOCK
                if read_this > size_central_dir_to_read:
                    read_this = size_central_dir_to_read
                if ZREAD(ziinit.z_filefunc, ziinit.filestream,buf_read,read_this) != read_this:
                    err=ZIP_ERRNO

                if err==ZIP_OK:
                    err = add_data_in_datablock(ziinit.central_dir,buf_read, read_this)
                size_central_dir_to_read-=read_this
            TRYFREE(buf_read)
        ziinit.begin_pos = byte_before_the_zipfile
        ziinit.number_entry = number_entry_CD

        if ZSEEK(ziinit.z_filefunc, ziinit.filestream, offset_central_dir+byte_before_the_zipfile,ZLIB_FILEFUNC_SEEK_SET)!=0:
            err=ZIP_ERRNO

    if globalcomment:
        *globalcomment = ziinit.globalcomment
    # #endif /* !NO_ADDFILEINEXISTINGZIP*/

    if err != ZIP_OK:
        # #ifndef NO_ADDFILEINEXISTINGZIP
        TRYFREE(ziinit.globalcomment)
        # #endif /* !NO_ADDFILEINEXISTINGZIP*/
        TRYFREE(zi)
        return None
    else:
        *zi = ziinit
        return zi

def zipOpen(pathname, append) -> "zipFile ZEXPORT":
    pathname: "char" = None
append: "int" = None
    return zipOpen2(pathname,append,None,None)

def zipOpenNewFileInZip3(file, filename, zipfi, extrafield_local, size_extrafield_local, extrafield_global, size_extrafield_global, comment, method, level, raw, windowBits, memLevel, strategy, password, crcForCrypting) -> "int ZEXPORT":
    file: "zipFile" = None
filename: "char" = None
zipfi: "zip_fileinfo" = None
extrafield_local: "void" = None
size_extrafield_local: "uInt" = None
extrafield_global: "void" = None
size_extrafield_global: "uInt" = None
comment: "char" = None
method: "int" = None
level: "int" = None
raw: "int" = None
windowBits: "int" = None
memLevel: "int" = None
strategy: "int" = None
password: "char" = None
crcForCrypting: "uLong" = None
    zi: "zip_internal" = None
    size_filename: "uInt" = None
    size_comment: "uInt" = None
    i: "uInt" = None
    err = ZIP_OK

    # #ifdef NOCRYPT
    if password != None:
        return ZIP_PARAMERROR
    # #endif

    if file == None:
        return ZIP_PARAMERROR
    if (method!=0) and (method!=Z_DEFLATED):
        return ZIP_PARAMERROR

    zi = file

    if zi.in_opened_file_inzip == 1:
        err = zipCloseFileInZip (file)
        if err != ZIP_OK:
            return err


    if filename==None:
        filename="-"

    if comment==None:
        size_comment = 0
    else:
        size_comment = strlen(comment)

    size_filename = strlen(filename)

    if zipfi == None:
        zi.ci.dosDate = 0
    else:
        if zipfi.dosDate != 0:
            zi.ci.dosDate = zipfi.dosDate
        else:
            zi.ci.dosDate = ziplocal_TmzDateToDosDate(zipfi.tmz_date,zipfi.dosDate)

    zi.ci.flag = 0
    if (level==8) or (level==9):
        zi.ci.flag |= 2
    if (level==2):
        zi.ci.flag |= 4
    if (level==1):
        zi.ci.flag |= 6
    if password != None:
        zi.ci.flag |= 1

    zi.ci.crc32 = 0
    zi.ci.method = method
    zi.ci.encrypt = 0
    zi.ci.stream_initialised = 0
    zi.ci.pos_in_buffered_data = 0
    zi.ci.raw = raw
    zi.ci.pos_local_header = ZTELL(zi.z_filefunc,zi.filestream)
    zi.ci.size_centralheader = SIZECENTRALHEADER + size_filename +
    size_extrafield_global + size_comment
    zi.ci.central_header = ALLOC(zi.ci.size_centralheader)

    ziplocal_putValue_inmemory(zi.ci.central_header,CENTRALHEADERMAGIC,4)
    # version info
    ziplocal_putValue_inmemory(zi.ci.central_header+4,VERSIONMADEBY,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+6,(uLong)20,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+8,zi.ci.flag,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+10,zi.ci.method,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+12,zi.ci.dosDate,4)
    ziplocal_putValue_inmemory(zi.ci.central_header+16,(uLong)0,4); /*crc*/
    ziplocal_putValue_inmemory(zi.ci.central_header+20,(uLong)0,4); /*compr size*/
    ziplocal_putValue_inmemory(zi.ci.central_header+24,(uLong)0,4); /*uncompr size*/
    ziplocal_putValue_inmemory(zi.ci.central_header+28,size_filename,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+30,size_extrafield_global,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+32,size_comment,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+34,(uLong)0,2); /*disk nm start*/

    if zipfi==None:
        ziplocal_putValue_inmemory(zi.ci.central_header+36,(uLong)0,2)
    else:
        ziplocal_putValue_inmemory(zi.ci.central_header+36,zipfi.internal_fa,2)

    if zipfi==None:
        ziplocal_putValue_inmemory(zi.ci.central_header+38,(uLong)0,4)
    else:
        ziplocal_putValue_inmemory(zi.ci.central_header+38,zipfi.external_fa,4)

    ziplocal_putValue_inmemory(zi.ci.central_header+42,zi.ci.pos_local_header- zi.add_position_when_writting_offset,4)

    for i in range(0, size_filename):
        *(zi.ci.central_header+SIZECENTRALHEADER+i) = *(filename+i)

    for i in range(0, size_extrafield_global):
        *(zi.ci.central_header+SIZECENTRALHEADER+size_filename+i) =
    *((extrafield_global)+i)

    for i in range(0, size_comment):
        *(zi.ci.central_header+SIZECENTRALHEADER+size_filename+
    size_extrafield_global+i) = *(comment+i)
    if zi.ci.central_header == None:
        return ZIP_INTERNALERROR

    # write the local header
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,LOCALHEADERMAGIC,4)

    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,(uLong)20,2);/* version needed to extract */
    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,zi.ci.flag,2)

    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,zi.ci.method,2)

    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,zi.ci.dosDate,4)

    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,(uLong)0,4); /* crc 32, unknown */
    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,(uLong)0,4); /* compressed size, unknown */
    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,(uLong)0,4); /* uncompressed size, unknown */

    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,size_filename,2)

    if err==ZIP_OK:
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,size_extrafield_local,2)

    if (err==ZIP_OK) and (size_filename>0):
        if ZWRITE(zi.z_filefunc,zi.filestream,filename,size_filename)!=size_filename:
            err = ZIP_ERRNO

    if (err==ZIP_OK) and (size_extrafield_local>0):
        if ZWRITE(zi.z_filefunc,zi.filestream,extrafield_local,size_extrafield_local) !=size_extrafield_local:
            err = ZIP_ERRNO

    zi.ci.stream.avail_in = (uInt)0
    zi.ci.stream.avail_out = Z_BUFSIZE
    zi.ci.stream.next_out = zi.ci.buffered_data
    zi.ci.stream.total_in = 0
    zi.ci.stream.total_out = 0

    if (err==ZIP_OK) and (zi.ci.method == Z_DEFLATED) and (not zi.ci.raw):
        zi.ci.stream.zalloc = (alloc_func)0
        zi.ci.stream.zfree = (free_func)0
        zi.ci.stream.opaque = (voidpf)0

        if windowBits>0:
            windowBits = -windowBits

        err = deflateInit2(zi.ci.stream, level, Z_DEFLATED, windowBits, memLevel, strategy)

        if err==Z_OK:
            zi.ci.stream_initialised = 1
    # #ifndef NOCRYPT
    zi.ci.crypt_header_size = 0
    if (err==Z_OK) and (password != None):
        bufHead = [None] * RAND_HEAD_LEN  # was char[RAND_HEAD_LEN]
        sizeHead: "int" = None
        zi.ci.encrypt = 1
        zi.ci.pcrc_32_tab = get_crc_table()
        # init_keys(password,zi->ci.keys,zi->ci.pcrc_32_tab);

        sizeHead=crypthead(password,bufHead,RAND_HEAD_LEN,zi.ci.keys,zi.ci.pcrc_32_tab,crcForCrypting)
        zi.ci.crypt_header_size = sizeHead

        if ZWRITE(zi.z_filefunc,zi.filestream,bufHead,sizeHead) != sizeHead:
            err = ZIP_ERRNO
    # #endif

    if err==Z_OK:
        zi.in_opened_file_inzip = 1
    return err

def zipOpenNewFileInZip2(file, filename, zipfi, extrafield_local, size_extrafield_local, extrafield_global, size_extrafield_global, comment, method, level, raw) -> "int ZEXPORT":
    file: "zipFile" = None
filename: "char" = None
zipfi: "zip_fileinfo" = None
extrafield_local: "void" = None
size_extrafield_local: "uInt" = None
extrafield_global: "void" = None
size_extrafield_global: "uInt" = None
comment: "char" = None
method: "int" = None
level: "int" = None
raw: "int" = None
    return zipOpenNewFileInZip3 (file, filename, zipfi, extrafield_local, size_extrafield_local, extrafield_global, size_extrafield_global, comment, method, level, raw, -MAX_WBITS, DEF_MEM_LEVEL, Z_DEFAULT_STRATEGY, None, 0)

def zipOpenNewFileInZip(file, filename, zipfi, extrafield_local, size_extrafield_local, extrafield_global, size_extrafield_global, comment, method, level) -> "int ZEXPORT":
    file: "zipFile" = None
filename: "char" = None
zipfi: "zip_fileinfo" = None
extrafield_local: "void" = None
size_extrafield_local: "uInt" = None
extrafield_global: "void" = None
size_extrafield_global: "uInt" = None
comment: "char" = None
method: "int" = None
level: "int" = None
    return zipOpenNewFileInZip2 (file, filename, zipfi, extrafield_local, size_extrafield_local, extrafield_global, size_extrafield_global, comment, method, level, 0)

def zipFlushWriteBuffer(zi) -> "local int":
    zi: "zip_internal" = None
    err = ZIP_OK

    if zi.ci.encrypt != 0:
        # #ifndef NOCRYPT
        i: "uInt" = None
        t: "int" = None
        for i in range(0, zi.ci.pos_in_buffered_data):
            zi.ci.buffered_data[i] = zencode(zi.ci.keys, zi.ci.pcrc_32_tab, zi.ci.buffered_data[i],t)
        # #endif
    if ZWRITE(zi.z_filefunc,zi.filestream,zi.ci.buffered_data,zi.ci.pos_in_buffered_data) !=zi.ci.pos_in_buffered_data:
        err = ZIP_ERRNO
    zi.ci.pos_in_buffered_data = 0
    return err

def zipWriteInFileInZip(file, buf, len) -> "int ZEXPORT":
    file: "zipFile" = None
buf: "void" = None
len: "unsigned" = None
    zi: "zip_internal" = None
    err = ZIP_OK

    if file == None:
        return ZIP_PARAMERROR
    zi = file

    if zi.in_opened_file_inzip == 0:
        return ZIP_PARAMERROR

    zi.ci.stream.next_in = buf
    zi.ci.stream.avail_in = len
    zi.ci.crc32 = crc32(zi.ci.crc32,buf,len)

    while (err==ZIP_OK) and (zi.ci.stream.avail_in>0):
        if zi.ci.stream.avail_out == 0:
            if zipFlushWriteBuffer(zi) == ZIP_ERRNO:
                err = ZIP_ERRNO
            zi.ci.stream.avail_out = Z_BUFSIZE
            zi.ci.stream.next_out = zi.ci.buffered_data


        if err != ZIP_OK:
            break

        if (zi.ci.method == Z_DEFLATED) and (not zi.ci.raw):
            uTotalOutBefore = zi.ci.stream.total_out
            err=deflate(zi.ci.stream, Z_NO_FLUSH)
            zi.ci.pos_in_buffered_data += (zi.ci.stream.total_out - uTotalOutBefore)

        else:
            uInt copy_this,i
            if zi.ci.stream.avail_in < zi.ci.stream.avail_out:
                copy_this = zi.ci.stream.avail_in
            else:
                copy_this = zi.ci.stream.avail_out
            for i in range(0, copy_this):
                *((zi.ci.stream.next_out)+i) =
            *((zi.ci.stream.next_in)+i)
                zi.ci.stream.avail_in -= copy_this
                zi.ci.stream.avail_out-= copy_this
                zi.ci.stream.next_in+= copy_this
                zi.ci.stream.next_out+= copy_this
                zi.ci.stream.total_in+= copy_this
                zi.ci.stream.total_out+= copy_this
                zi.ci.pos_in_buffered_data += copy_this

    return err

def zipCloseFileInZipRaw(file, uncompressed_size, crc32) -> "int ZEXPORT":
    file: "zipFile" = None
uncompressed_size: "uLong" = None
crc32: "uLong" = None
    zi: "zip_internal" = None
    compressed_size: "uLong" = None
    err = ZIP_OK

    if file == None:
        return ZIP_PARAMERROR
    zi = file

    if zi.in_opened_file_inzip == 0:
        return ZIP_PARAMERROR
    zi.ci.stream.avail_in = 0

    if (zi.ci.method == Z_DEFLATED) and (not zi.ci.raw):
        while err==ZIP_OK:
            uTotalOutBefore: "uLong" = None
            if zi.ci.stream.avail_out == 0:
                if zipFlushWriteBuffer(zi) == ZIP_ERRNO:
                    err = ZIP_ERRNO
                zi.ci.stream.avail_out = Z_BUFSIZE
                zi.ci.stream.next_out = zi.ci.buffered_data
            uTotalOutBefore = zi.ci.stream.total_out
            err=deflate(zi.ci.stream, Z_FINISH)
            zi.ci.pos_in_buffered_data += (zi.ci.stream.total_out - uTotalOutBefore)

    if err==Z_STREAM_END:
        err=ZIP_OK
        /* self is normal */

    if (zi.ci.pos_in_buffered_data>0) and (err==ZIP_OK):
        if zipFlushWriteBuffer(zi)==ZIP_ERRNO:
            err = ZIP_ERRNO

    if (zi.ci.method == Z_DEFLATED) and (not zi.ci.raw):
        err=deflateEnd(zi.ci.stream)
        zi.ci.stream_initialised = 0

    if not zi.ci.raw:
        crc32 = zi.ci.crc32
        uncompressed_size = zi.ci.stream.total_in
    compressed_size = zi.ci.stream.total_out
    # #ifndef NOCRYPT
    compressed_size += zi.ci.crypt_header_size
    # #endif

    ziplocal_putValue_inmemory(zi.ci.central_header+16,crc32,4); /*crc*/
    ziplocal_putValue_inmemory(zi.ci.central_header+20, compressed_size,4); /*compr size*/
    if zi.ci.stream.data_type == Z_ASCII:
        ziplocal_putValue_inmemory(zi.ci.central_header+36,Z_ASCII,2)
    ziplocal_putValue_inmemory(zi.ci.central_header+24, uncompressed_size,4); /*uncompr size*/

    if err==ZIP_OK:
        err = add_data_in_datablock(zi.central_dir,zi.ci.central_header, zi.ci.size_centralheader)
    free(zi.ci.central_header)

    if err==ZIP_OK:
        cur_pos_inzip = ZTELL(zi.z_filefunc,zi.filestream)
        if ZSEEK(zi.z_filefunc,zi.filestream, zi.ci.pos_local_header + 14,ZLIB_FILEFUNC_SEEK_SET)!=0:
            err = ZIP_ERRNO

        if err==ZIP_OK:
            err = ziplocal_putValue(zi.z_filefunc,zi.filestream,crc32,4); /* crc 32, unknown */

        if err==ZIP_OK:
            /* compressed size, unknown */
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,compressed_size,4)

        if err==ZIP_OK:
            /* uncompressed size, unknown */
        err = ziplocal_putValue(zi.z_filefunc,zi.filestream,uncompressed_size,4)

        if ZSEEK(zi.z_filefunc,zi.filestream, cur_pos_inzip,ZLIB_FILEFUNC_SEEK_SET)!=0:
            err = ZIP_ERRNO

    zi.number_entry += 1
    zi.in_opened_file_inzip = 0

    return err

def zipCloseFileInZip(file) -> "int ZEXPORT":
    file: "zipFile" = None
    return zipCloseFileInZipRaw (file,0,0)

def zipClose(file, global_comment) -> "int ZEXPORT":
    file: "zipFile" = None
global_comment: "char" = None
    zi: "zip_internal" = None
    err = 0
    size_centraldir = 0
    centraldir_pos_inzip: "uLong" = None
    size_global_comment: "uInt" = None
    if file == None:
        return ZIP_PARAMERROR
    zi = file

    if zi.in_opened_file_inzip == 1:
        err = zipCloseFileInZip (file)

    # #ifndef NO_ADDFILEINEXISTINGZIP
    if global_comment==None:
        global_comment = zi.globalcomment
    # #endif
    if global_comment==None:
        size_global_comment = 0
    else:
        size_global_comment = strlen(global_comment)

    centraldir_pos_inzip = ZTELL(zi.z_filefunc,zi.filestream)
    if err==ZIP_OK:
        ldi = zi.central_dir.first_block
        while ldi!=None:
            if (err==ZIP_OK) and (ldi.filled_in_this_block>0):
                if ZWRITE(zi.z_filefunc,zi.filestream, ldi.data,ldi.filled_in_this_block) !=ldi.filled_in_this_block:
                    err = ZIP_ERRNO

            size_centraldir += ldi.filled_in_this_block
            ldi = ldi.next_datablock
    free_datablock(zi.central_dir.first_block)

    if err==ZIP_OK:
        /* Magic End */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,ENDHEADERMAGIC,4)

    if err==ZIP_OK:
        /* number of self disk */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,(uLong)0,2)

    if err==ZIP_OK:
        /* number of the disk with the start of the central directory */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,(uLong)0,2)

    if err==ZIP_OK:
        /* total number of entries in the central dir on self disk */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,zi.number_entry,2)

    if err==ZIP_OK:
        /* total number of entries in the central dir */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,zi.number_entry,2)

    if err==ZIP_OK:
        /* size of the central directory */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,size_centraldir,4)

    if err==ZIP_OK:
        /* offset of start of central directory with respect to the
    starting disk number */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream, (centraldir_pos_inzip - zi.add_position_when_writting_offset),4)

    if err==ZIP_OK:
        /* zipfile comment length */
    err = ziplocal_putValue(zi.z_filefunc,zi.filestream,size_global_comment,2)

    if (err==ZIP_OK) and (size_global_comment>0):
        if ZWRITE(zi.z_filefunc,zi.filestream, global_comment,size_global_comment) != size_global_comment:
            err = ZIP_ERRNO

    if ZCLOSE(zi.z_filefunc,zi.filestream) != 0:
        if err == ZIP_OK:
            err = ZIP_ERRNO

    # #ifndef NO_ADDFILEINEXISTINGZIP
    TRYFREE(zi.globalcomment)
    # #endif
    TRYFREE(zi)

    return err
