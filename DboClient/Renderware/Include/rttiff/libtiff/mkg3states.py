# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/mkg3states.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/mkg3states.c` (437 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# "$Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/mkg3states.c#1 $

#
# Copyright (c) 1991-1997 Sam Leffler
# Copyright (c) 1991-1997 Silicon Graphics, Inc.
#
# Permission to use, copy, modify, distribute, and sell this software and
# its documentation for any purpose is hereby granted without fee, provided
# that (i) the above copyright notices and this permission notice appear in
# all copies of the software and related documentation, and (ii) the names of
# Sam Leffler and Silicon Graphics may not be used in any advertising or
# publicity relating to the software without the specific, prior written
# permission of Sam Leffler and Silicon Graphics.
#
# THE SOFTWARE IS PROVIDED "AS-IS" AND WITHOUT WARRANTY OF ANY KIND,
# EXPRESS, IMPLIED OR OTHERWISE, INCLUDING WITHOUT LIMITATION, ANY
# WARRANTY OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.
#
# IN NO EVENT SHALL SAM LEFFLER OR SILICON GRAPHICS BE LIABLE FOR
# ANY SPECIAL, INCIDENTAL, INDIRECT OR CONSEQUENTIAL DAMAGES OF ANY KIND,
# OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
# WHETHER OR NOT ADVISED OF THE POSSIBILITY OF DAMAGE, AND ON ANY THEORY OF
# LIABILITY, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE
# OF THIS SOFTWARE.

# Initialise fax decoder tables
# Decoder support is derived, with permission, from the code
# in Frank Cringle's viewfax program;
# Copyright (C) 1990, 1995  Frank D. Cringle.
# #if defined(unix) || defined(__unix)  (preprocessor? i barely know her)
from port import *  # noqa: F403 (it is fine)
# #else
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
# #endif

from tif_fax3 import *  # noqa: F403 (it is fine)

streq = lambda a,b: (strcmp(a,b) == 0)

# NB: can't use names in tif_fax3.h 'cuz they are declared const
MainTable = [None] * 128  # was TIFFFaxTabEnt[128]
WhiteTable = [None] * 4096  # was TIFFFaxTabEnt[4096]
BlackTable = [None] * 8192  # was TIFFFaxTabEnt[8192]

@dataclass  # was a struct
class proto:
    self.code: "uint16" = None
    /* right justified, lsb-first, zero filled */
    uint16 val; /* (pixel count)<<4 + code width */

static struct proto Pass[] = [  # initializer list, now a list
    ,
    ,
    ]

static struct proto Horiz[] = [  # initializer list, now a list
    ,
    ,
    ]

static struct proto V0[] = [  # initializer list, now a list
    ,
    ,
    ]

static struct proto VR[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ]

static struct proto VL[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ]

static struct proto Ext[] = [  # initializer list, now a list
    ,
    ,
    ]

static struct proto EOLV[] = [  # initializer list, now a list
    ,
    ,
    ]

static struct proto MakeUpW[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]

static struct proto MakeUpB[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]

static struct proto MakeUp[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]

static struct proto TermW[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]

static struct proto TermB[] = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]

static struct proto EOLH[] = [  # initializer list, now a list
    ,
    ,
    ]

void: "static" = None
def FillTable(T, Size, P, State):
    limit = 1 << Size

    while P.val:
        width = P.val & 15
        param = P.val >> 4
        incr = 1 << width
        code: "int" = None
        while True:  # was: for(code = P->code; code < limit; code += incr)  TODO(snake): figure out what this loop does
            E = T+code
            E.State = State
            E.Width = width
            E.Param = param
        P += 1

storage_class = ""
const_class = ""
packoutput = 1
prebrace = ""
postbrace = ""

void
def WriteTable(fd, T, Size, name):
    i: "int" = None
    sep: "char" = None

    fprintf(fd, "%s %s TIFFFaxTabEnt %s[%d] = [", storage_class, const_class, name, Size)
    if packoutput:
        sep = "\n"
        for i in range(0, Size):
            fprintf(fd, "%s%s%d,%d,%d%s", sep, prebrace, T.State, T.Width, T.Param, postbrace)
            if ((i+1) % 12) == 0:
                sep = ",\n"
            else:
                sep = ","
            T += 1
    else:
        sep = "\n "
        for i in range(0, Size):
            fprintf(fd, "%s%s%3d,%3d,%4d%s", sep, prebrace, T.State, T.Width, T.Param, postbrace)
            if ((i+1) % 6) == 0:
                sep = ",\n "
            else:
                sep = ","
            T += 1
    fprintf(fd, "\n};\n")

# initialise the huffman code tables
int
main(int argc, char* argv[])
    fd: "FILE" = None
    outputfile: "char" = None
    c: "int" = None
    optind: "int" = None
    optarg: "char" = None

    while (c = getopt(argc, argv, "c:s:bp")) != -1:
        match c:
            case 'c':
                const_class = optarg
            break
            case 's':
                storage_class = optarg
            break
            case 'p':
                packoutput = 0
            break
            case 'b':
                prebrace = "{"
            postbrace = "}"
            break
            case '?':
                fprintf(stderr, "usage: %s [-c const] [-s storage] [-p] [-b] file\n", argv[0])
            return (-1)
    outputfile = optind < argc ? argv[optind] : "g3states.h"
    fd = fopen(outputfile, "w")
    if fd == None:
        fprintf(stderr, "%s: %s: Cannot create output file.\n", argv[0], outputfile)
        return (-2)
    FillTable(MainTable, 7, Pass, S_Pass)
    FillTable(MainTable, 7, Horiz, S_Horiz)
    FillTable(MainTable, 7, V0, S_V0)
    FillTable(MainTable, 7, VR, S_VR)
    FillTable(MainTable, 7, VL, S_VL)
    FillTable(MainTable, 7, Ext, S_Ext)
    FillTable(MainTable, 7, EOLV, S_EOL)
    FillTable(WhiteTable, 12, MakeUpW, S_MakeUpW)
    FillTable(WhiteTable, 12, MakeUp, S_MakeUp)
    FillTable(WhiteTable, 12, TermW, S_TermW)
    FillTable(WhiteTable, 12, EOLH, S_EOL)
    FillTable(BlackTable, 13, MakeUpB, S_MakeUpB)
    FillTable(BlackTable, 13, MakeUp, S_MakeUp)
    FillTable(BlackTable, 13, TermB, S_TermB)
    FillTable(BlackTable, 13, EOLH, S_EOL)

    fprintf(fd, "/* WARNING, this file was automatically generated by the\n")
    fprintf(fd, "    mkg3states program */\n")
    fprintf(fd, "#include \"tiff.h\"\n")
    fprintf(fd, "#include \"tif_fax3.h\"\n")
    WriteTable(fd, MainTable, 128, "TIFFFaxMainTable")
    WriteTable(fd, WhiteTable, 4096, "TIFFFaxWhiteTable")
    WriteTable(fd, BlackTable, 8192, "TIFFFaxBlackTable")
    fclose(fd)
    return (0)
