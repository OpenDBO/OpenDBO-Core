# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/mztools.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/mztools.c` (282 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Additional tools for Minizip
# Code: Xavier Roche '2004
# License: Same as ZLIB (www.gzip.org)

# Code
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)
from unzip import *  # noqa: F403 (it is fine)

READ_8 = lambda adr: ((unsigned char)*(adr))
READ_16 = lambda adr: ( READ_8(adr) | (READ_8(adr+1) << 8) )
READ_32 = lambda adr: ( READ_16(adr) | (READ_16((adr)+2) << 16) )

WRITE_8 = lambda buff, n: do {
*((buff)) = ((n) & 0xff); \
while 0:
    WRITE_16 = lambda buff, n: do {
    WRITE_8((buff), n); \
WRITE_8(((buff)) + 1, (n) >> 8); \
while 0:
    WRITE_32 = lambda buff, n: do {
    WRITE_16((buff), (n) & 0xffff); \
WRITE_16((buff) + 2, (n) >> 16); \
while 0:

    def unzRepair(file, fileOut, fileOutTmp, nRecovered, bytesRecovered) -> "int ZEXPORT":
        file: "char" = None
fileOut: "char" = None
fileOutTmp: "char" = None
nRecovered: "uLong" = None
bytesRecovered: "uLong" = None
    err = Z_OK
    fpZip = fopen(file, "rb")
    fpOut = fopen(fileOut, "wb")
    fpOutCD = fopen(fileOutTmp, "wb")
    if fpZip != None and fpOut != None:
        entries = 0
        totalBytes = 0
        header = [None] * 30  # was char[30]
        filename = [None] * 256  # was char[256]
        extra = [None] * 1024  # was char[1024]
        offset = 0
        offsetCD = 0
        while fread(header, 1, 30, fpZip) == 30:
            currentOffset = offset

            # File entry
            if READ_32(header) == 0x04034b50:
                version = READ_16(header + 4)
                gpflag = READ_16(header + 6)
                method = READ_16(header + 8)
                filetime = READ_16(header + 10)
                filedate = READ_16(header + 12)
                crc = READ_32(header + 14); /* crc */
                cpsize = READ_32(header + 18); /* compressed size */
                uncpsize = READ_32(header + 22); /* uncompressed sz */
                fnsize = READ_16(header + 26); /* file name length */
                extsize = READ_16(header + 28); /* extra field length */
                filename[0] = extra[0] = '\0'

                # Header
                if fwrite(header, 1, 30, fpOut) == 30:
                    offset += 30
                else:
                    err = Z_ERRNO
                    break

                # Filename
                if fnsize > 0:
                    if fread(filename, 1, fnsize, fpZip) == fnsize:
                        if fwrite(filename, 1, fnsize, fpOut) == fnsize:
                            offset += fnsize
                        else:
                            err = Z_ERRNO
                            break
                    else:
                        err = Z_ERRNO
                        break
                else:
                    err = Z_STREAM_ERROR
                    break

                # Extra field
                if extsize > 0:
                    if fread(extra, 1, extsize, fpZip) == extsize:
                        if fwrite(extra, 1, extsize, fpOut) == extsize:
                            offset += extsize
                        else:
                            err = Z_ERRNO
                            break
                    else:
                        err = Z_ERRNO
                        break

                # Data
                if True:  # scoped block (python does not have those, so here is an if)
                    dataSize = cpsize
                    if dataSize == 0:
                        dataSize = uncpsize
                    if dataSize > 0:
                        data = malloc(dataSize)
                        if data != None:
                            if fread(data, 1, dataSize, fpZip) == dataSize:
                                if fwrite(data, 1, dataSize, fpOut) == dataSize:
                                    offset += dataSize
                                    totalBytes += dataSize
                                else:
                                    err = Z_ERRNO
                            else:
                                err = Z_ERRNO
                            free(data)
                            if err != Z_OK:
                                break
                        else:
                            err = Z_MEM_ERROR
                            break

                # Central directory entry
                if True:  # scoped block (python does not have those, so here is an if)
                    header = [None] * 46  # was char[46]
                    comment = ""
                    comsize = strlen(comment)
                    WRITE_32(header, 0x02014b50)
                    WRITE_16(header + 4, version)
                    WRITE_16(header + 6, version)
                    WRITE_16(header + 8, gpflag)
                    WRITE_16(header + 10, method)
                    WRITE_16(header + 12, filetime)
                    WRITE_16(header + 14, filedate)
                    WRITE_32(header + 16, crc)
                    WRITE_32(header + 20, cpsize)
                    WRITE_32(header + 24, uncpsize)
                    WRITE_16(header + 28, fnsize)
                    WRITE_16(header + 30, extsize)
                    WRITE_16(header + 32, comsize)
                    WRITE_16(header + 34, 0); /* disk # */
                    WRITE_16(header + 36, 0); /* int attrb */
                    WRITE_32(header + 38, 0); /* ext attrb */
                    WRITE_32(header + 42, currentOffset)
                    # Header
                    if fwrite(header, 1, 46, fpOutCD) == 46:
                        offsetCD += 46

                        # Filename
                        if fnsize > 0:
                            if fwrite(filename, 1, fnsize, fpOutCD) == fnsize:
                                offsetCD += fnsize
                            else:
                                err = Z_ERRNO
                                break
                        else:
                            err = Z_STREAM_ERROR
                            break

                        # Extra field
                        if extsize > 0:
                            if fwrite(extra, 1, extsize, fpOutCD) == extsize:
                                offsetCD += extsize
                            else:
                                err = Z_ERRNO
                                break

                        # Comment field
                        if comsize > 0:
                            if fwrite(comment, 1, comsize, fpOutCD) == comsize:
                                offsetCD += comsize
                            else:
                                err = Z_ERRNO
                                break


                    else:
                        err = Z_ERRNO
                        break

                # Success
                entries += 1

            else:
                break

        # Final central directory
        if True:  # scoped block (python does not have those, so here is an if)
            entriesZip = entries
            header = [None] * 22  # was char[22]
            comment = ""  # "ZIP File recovered by zlib/minizip/mztools";
            comsize = strlen(comment)
            if entriesZip > 0xffff:
                entriesZip = 0xffff
            WRITE_32(header, 0x06054b50)
            WRITE_16(header + 4, 0); /* disk # */
            WRITE_16(header + 6, 0); /* disk # */
            WRITE_16(header + 8, entriesZip); /* hack */
            WRITE_16(header + 10, entriesZip); /* hack */
            WRITE_32(header + 12, offsetCD); /* size of CD */
            WRITE_32(header + 16, offset); /* offset to CD */
            WRITE_16(header + 20, comsize); /* comment */

            # Header
            if fwrite(header, 1, 22, fpOutCD) == 22:

                # Comment field
                if comsize > 0:
                    if fwrite(comment, 1, comsize, fpOutCD) != comsize:
                        err = Z_ERRNO

            else:
                err = Z_ERRNO

        # Final merge (file + central directory)
        fclose(fpOutCD)
        if err == Z_OK:
            fpOutCD = fopen(fileOutTmp, "rb")
            if fpOutCD != None:
                nRead: "int" = None
                buffer = [None] * 8192  # was char[8192]
                while (nRead = fread(buffer, 1, len(buffer), fpOutCD)) > 0:
                    if fwrite(buffer, 1, nRead, fpOut) != nRead:
                        err = Z_ERRNO
                        break
                fclose(fpOutCD)

        # Close
        fclose(fpZip)
        fclose(fpOut)

        # Wipe temporary file
        remove(fileOutTmp)

        # Number of recovered entries
        if err == Z_OK:
            if nRecovered != None:
                *nRecovered = entries
            if bytesRecovered != None:
                *bytesRecovered = totalBytes
    else:
        err = Z_STREAM_ERROR
    return err
