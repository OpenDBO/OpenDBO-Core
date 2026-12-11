# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_fax3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_fax3.h` (523 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Id: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_fax3.h#1 $

#
# Copyright (c) 1990-1997 Sam Leffler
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

# #ifndef _FAX3_  (preprocessor? i barely know her)
_FAX3_ = True
#
# TIFF Library.
#
# CCITT Group 3 (T.4) and Group 4 (T.6) Decompression Support.
#
# Decoder support is derived, with permission, from the code
# in Frank Cringle's viewfax program;
# Copyright (C) 1990, 1995  Frank D. Cringle.
from tiff import *  # noqa: F403 (it is fine)

#
# To override the default routine used to image decoded
# spans one can use the pseduo tag TIFFTAG_FAXFILLFUNC.
# The routine must have the type signature given below;
# for example:
#
# fillruns(unsigned char* buf, uint32* runs, uint32* erun, uint32 lastx)
#
# where buf is place to set the bits, runs is the array of b&w run
# lengths (white then black), erun is the last run in the array, and
# lastx is the width of the row in pixels.  Fill routines can assume
# the run array has room for at least lastx runs and can overwrite
# data in the run array as needed (e.g. to append zero runs to bring
# the count up to a nice multiple).
# typedef	void (*TIFFFaxFillFunc)(unsigned char*, uint32*, uint32*, uint32)

#
# The default run filler; made external for other decoders.
# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif
    extern void _TIFFFax3fillruns(unsigned char*, uint32*, uint32*, uint32)
    # #if defined(__cplusplus)
# #endif


# finite state machine codes
S_Null = 0
S_Pass = 1
S_Horiz = 2
S_V0 = 3
S_VR = 4
S_VL = 5
S_Ext = 6
S_TermW = 7
S_TermB = 8
S_MakeUpW = 9
S_MakeUpB = 10
S_MakeUp = 11
S_EOL = 12

# typedef struct {		/* state table entry */
State: "char" = None
/* see above */
Width: "char" = None
/* width of code in bits */
Param: "uint32" = None
/* unsigned 32-bit run length in bits */

TIFFFaxMainTable = [None] * 0  # was TIFFFaxTabEnt[]
TIFFFaxWhiteTable = [None] * 0  # was TIFFFaxTabEnt[]
TIFFFaxBlackTable = [None] * 0  # was TIFFFaxTabEnt[]

#
# The following macros define the majority of the G3/G4 decoder
# algorithm using the state tables defined elsewhere.  To build
# a decoder you need some setup code and some glue code. Note
# that you may also need/want to change the way the NeedBits*
# macros get input data if, for example, you know the data to be
# decoded is properly aligned and oriented (doing so before running
# the decoder can be a big performance win).
#
# Consult the decoder in the TIFF library for an idea of what you
# need to define and setup to make use of these definitions.
#
# NB: to enable a debugging version of these macros define FAX3_DEBUG
# before including this file.  Trace output goes to stdout.

# #ifndef EndOfData
EndOfData = lambda : (cp >= ep)
# #endif
#
# Need <=8 or <=16 bits of input data.  Unlike viewfax we
# cannot use/assume a word-aligned, properly bit swizzled
# input data set because data may come from an arbitrarily
# aligned, read-only source such as a memory-mapped file.
# Note also that the viewfax decoder does not check for
# running off the end of the input data buffer.  This is
# possible for G3-encoded data because it prescans the input
# data to count EOL markers, but can cause problems for G4
# data.  In any event, we don't prescan and must watch for
# running out of data since we can't permit the library to
# scan past the end of the input data buffer.
#
# Finally, note that we must handle remaindered data at the end
# of a strip specially.  The coder asks for a fixed number of
# bits when scanning for the next code.  This may be more bits
# than are actually present in the data stream.  If we appear
# to run out of data but still have some number of valid bits
# remaining then we makeup the requested amount with zeros and
# return successfully.  If the returned data is incorrect then
# we should be called again and get a premature EOF error;
# otherwise we should get the right answer.
# #ifndef NeedBits8
NeedBits8 = lambda n,eoflab: do {
if BitsAvail < (n):
    { \
if EndOfData():
    { \
if BitsAvail == 0:
    /* no valid bits */ \
raise GotoError('eoflab')  # python does not do goto. we are sorry.
\
BitsAvail = (n); /* pad with zeros */ \
else:
    { \
BitAcc |= (bitmap[*cp += 1])<<BitsAvail; \
BitsAvail += 8
\
\
\
while 0:
    # #endif
    # #ifndef NeedBits16
    NeedBits16 = lambda n,eoflab: do {
    if BitsAvail < (n):
        { \
if EndOfData():
    { \
if BitsAvail == 0:
    /* no valid bits */ \
raise GotoError('eoflab')  # python does not do goto. we are sorry.
\
BitsAvail = (n); /* pad with zeros */ \
else:
    { \
BitAcc |= (bitmap[*cp += 1])<<BitsAvail; \
if (BitsAvail += 8) < (n):
    { \
if EndOfData():
    { \
# NB: we know BitsAvail is non-zero here
\
BitsAvail = (n); /* pad with zeros */ \
else:
    { \
BitAcc |= (bitmap[*cp += 1])<<BitsAvail; \
BitsAvail += 8
\
\
\
\
\
while 0:
    # #endif
    GetBits = lambda n: (BitAcc & ((1<<(n))-1))
    ClrBits = lambda n: do {
    BitsAvail -= (n); \
BitAcc >>= (n); \
while 0:

    # #ifdef FAX3_DEBUG
    StateNames = [  # initializer list, now a list
        "Null   ",
        "Pass   ",
        "Horiz  ",
        "V0     ",
        "VR     ",
        "VL     ",
        "Ext    ",
        "TermW  ",
        "TermB  ",
        "MakeUpW",
        "MakeUpB",
        "MakeUp ",
        "EOL    ",
        ]
DEBUG_SHOW = putchar(BitAcc & (1 << t) ? '1' : '0')
LOOKUP8 = lambda wid,tab,eoflab: do {
t: "int" = None
\
NeedBits8(wid,eoflab); \
TabEnt = tab + GetBits(wid); \
print("%08lX/%d: %s%5d\t", BitAcc, BitsAvail, \ StateNames[TabEnt.State], TabEnt.Param); \
for t in range(0, TabEnt.Width):
    \
DEBUG_SHOW
\
putchar('\n'); \
fflush(stdout); \
ClrBits(TabEnt.Width); \
while 0:
    LOOKUP16 = lambda wid,tab,eoflab: do {
    t: "int" = None
    \
NeedBits16(wid,eoflab); \
TabEnt = tab + GetBits(wid); \
print("%08lX/%d: %s%5d\t", BitAcc, BitsAvail, \ StateNames[TabEnt.State], TabEnt.Param); \
for t in range(0, TabEnt.Width):
    \
DEBUG_SHOW
\
putchar('\n'); \
fflush(stdout); \
ClrBits(TabEnt.Width); \
while 0:

    SETVAL = lambda x: do {
    *pa += 1 = RunLength + (x); \
print("SETVAL: %d\t%d\n", RunLength + (x), a0); \
a0 += x
\
RunLength = 0
\
while 0:
    # #else
    LOOKUP8 = lambda wid,tab,eoflab: do {
    NeedBits8(wid,eoflab); \
TabEnt = tab + GetBits(wid); \
ClrBits(TabEnt.Width); \
while 0:
    LOOKUP16 = lambda wid,tab,eoflab: do {
    NeedBits16(wid,eoflab); \
TabEnt = tab + GetBits(wid); \
ClrBits(TabEnt.Width); \
while 0:

    #
    # Append a run to the run length array for the
    # current row and reset decoding state.
    SETVAL = lambda x: do {
    *pa += 1 = RunLength + (x); \
a0 += (x); \
RunLength = 0
\
while 0:
    # #endif

    #
    # Synchronize input decoding at the start of each
    # row by scanning for an EOL (if appropriate) and
    # skipping any trash data that might be present
    # after a decoding error.  Note that the decoding
    # done elsewhere that recognizes an EOL only consumes
    # 11 consecutive zero bits.  This means that if EOLcnt
    # is non-zero then we still need to scan for the final flag
    # bit that is part of the EOL code.
    SYNC_EOL = lambda eoflab: do {
    if EOLcnt == 0:
        { \
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { \
NeedBits16(11,eoflab); \
if GetBits(11) == 0:
    \
break
\
ClrBits(1); \
\
\
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { \
NeedBits8(8,eoflab); \
if GetBits(8):
    \
break
\
ClrBits(8); \
\
while GetBits(1) == 0:
    \
ClrBits(1); \
ClrBits(1); /* EOL bit */ \
EOLcnt = 0
/* reset EOL counter/flag */ \
while 0:

    #
    # Cleanup the array of runs after decoding a row.
    # We adjust final runs to insure the user buffer is not
    # overwritten and/or undecoded area is white filled.
    CLEANUP_RUNS = lambda : do {
    if RunLength:
        \
SETVAL(0); \
if a0 != lastx:
    { \
badlength(a0, lastx); \
while a0 > lastx and pa > thisrun:
    \
a0 -= *pa -= 1
\
if a0 < lastx:
    { \
if a0 < 0:
    \
a0 = 0
\
if (pa-thisrun)&1:
    \
SETVAL(0); \
SETVAL(lastx - a0); \
elif a0 > lastx:
    { \
SETVAL(lastx); \
SETVAL(0); \
\
\
while 0:

    #
    # Decode a line of 1D-encoded data.
    #
    # The line expanders are written as macros so that they can be reused
    # but still have direct access to the local variables of the "calling"
    # function.
    #
    # Note that unlike the original version we have to explicitly test for
    # a0 >= lastx after each black/white run is decoded.  This is because
    # the original code depended on the input data being zero-padded to
    # insure the decoder recognized an EOL before running out of data.
    EXPAND1D = lambda eoflab: do {
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        { \
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { \
LOOKUP16(12, TIFFFaxWhiteTable, eof1d); \
match TabEnt.State:
    { \
case S_EOL:
    \
EOLcnt = 1
\
raise GotoError('done1d')  # python does not do goto. we are sorry.
\
case S_TermW:
    \
SETVAL(TabEnt.Param); \
raise GotoError('doneWhite1d')  # python does not do goto. we are sorry.
\
case S_MakeUpW:
    \
case S_MakeUp:
    \
a0 += TabEnt.Param
\
RunLength += TabEnt.Param
\
break
\
case _:
    \
unexpected("WhiteTable", a0); \
raise GotoError('done1d')  # python does not do goto. we are sorry.
\
\
\
doneWhite1d: \
if a0 >= lastx:
    \
raise GotoError('done1d')  # python does not do goto. we are sorry.
\
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { \
LOOKUP16(13, TIFFFaxBlackTable, eof1d); \
match TabEnt.State:
    { \
case S_EOL:
    \
EOLcnt = 1
\
raise GotoError('done1d')  # python does not do goto. we are sorry.
\
case S_TermB:
    \
SETVAL(TabEnt.Param); \
raise GotoError('doneBlack1d')  # python does not do goto. we are sorry.
\
case S_MakeUpB:
    \
case S_MakeUp:
    \
a0 += TabEnt.Param
\
RunLength += TabEnt.Param
\
break
\
case _:
    \
unexpected("BlackTable", a0); \
raise GotoError('done1d')  # python does not do goto. we are sorry.
\
\
\
doneBlack1d: \
if a0 >= lastx:
    \
raise GotoError('done1d')  # python does not do goto. we are sorry.
\
\
eof1d: \
prematureEOF(a0); \
CLEANUP_RUNS(); \
raise GotoError('eoflab')  # python does not do goto. we are sorry.
\
done1d: \
CLEANUP_RUNS(); \
while 0:

    #
    # Update the value of b1 using the array
    # of runs for the reference line.
    CHECK_b1 = do {
    if pa != thisrun:
        while (b1 <= a0 and b1 < lastx) { \
b1 += pb[0] + pb[1]
\
pb += 2
\
\
while 0:

    #
    # Expand a row of 2D-encoded data.
    EXPAND2D = lambda eoflab: do {
    while a0 < lastx:
        { \
LOOKUP8(7, TIFFFaxMainTable, eof2d); \
match TabEnt.State:
    { \
case S_Pass:
    \
CHECK_b1
\
b1 += *pb += 1
\
RunLength += b1 - a0
\
a0 = b1
\
b1 += *pb += 1
\
break
\
case S_Horiz:
    \
if (pa-thisrun)&1:
    { \
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { /* black first */ \
LOOKUP16(13, TIFFFaxBlackTable, eof2d); \
match TabEnt.State:
    { \
case S_TermB:
    \
SETVAL(TabEnt.Param); \
raise GotoError('doneWhite2da')  # python does not do goto. we are sorry.
\
case S_MakeUpB:
    \
case S_MakeUp:
    \
a0 += TabEnt.Param
\
RunLength += TabEnt.Param
\
break
\
case _:
    \
raise GotoError('badBlack2d')  # python does not do goto. we are sorry.
\
\
\
doneWhite2da:
    pass  # TODO(snake): port the rest of this
\
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { /* then white */ \
LOOKUP16(12, TIFFFaxWhiteTable, eof2d); \
match TabEnt.State:
    { \
case S_TermW:
    \
SETVAL(TabEnt.Param); \
raise GotoError('doneBlack2da')  # python does not do goto. we are sorry.
\
case S_MakeUpW:
    \
case S_MakeUp:
    \
a0 += TabEnt.Param
\
RunLength += TabEnt.Param
\
break
\
case _:
    \
raise GotoError('badWhite2d')  # python does not do goto. we are sorry.
\
\
\
doneBlack2da:
    pass  # TODO(snake): port the rest of this
\
else:
    { \
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { /* white first */ \
LOOKUP16(12, TIFFFaxWhiteTable, eof2d); \
match TabEnt.State:
    { \
case S_TermW:
    \
SETVAL(TabEnt.Param); \
raise GotoError('doneWhite2db')  # python does not do goto. we are sorry.
\
case S_MakeUpW:
    \
case S_MakeUp:
    \
a0 += TabEnt.Param
\
RunLength += TabEnt.Param
\
break
\
case _:
    \
raise GotoError('badWhite2d')  # python does not do goto. we are sorry.
\
\
\
doneWhite2db:
    pass  # TODO(snake): port the rest of this
\
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    { /* then black */ \
LOOKUP16(13, TIFFFaxBlackTable, eof2d); \
match TabEnt.State:
    { \
case S_TermB:
    \
SETVAL(TabEnt.Param); \
raise GotoError('doneBlack2db')  # python does not do goto. we are sorry.
\
case S_MakeUpB:
    \
case S_MakeUp:
    \
a0 += TabEnt.Param
\
RunLength += TabEnt.Param
\
break
\
case _:
    \
raise GotoError('badBlack2d')  # python does not do goto. we are sorry.
\
\
\
doneBlack2db:
    pass  # TODO(snake): port the rest of this
\
\
CHECK_b1
\
break
\
case S_V0:
    \
CHECK_b1
\
SETVAL(b1 - a0); \
b1 += *pb += 1
\
break
\
case S_VR:
    \
CHECK_b1
\
SETVAL(b1 - a0 + TabEnt.Param); \
b1 += *pb += 1
\
break
\
case S_VL:
    \
CHECK_b1
\
SETVAL(b1 - a0 - TabEnt.Param); \
b1 -= *pb -= 1
\
break
\
case S_Ext:
    \
*pa += 1 = lastx - a0
\
extension(a0); \
raise GotoError('eol2d')  # python does not do goto. we are sorry.
\
case S_EOL:
    \
*pa += 1 = lastx - a0
\
NeedBits8(5,eof2d); \
if GetBits(5):
    \
unexpected("EOL", a0); \
EOLcnt = 1
\
raise GotoError('eol2d')  # python does not do goto. we are sorry.
\
case _:
    \
badMain2d: \
unexpected("MainTable", a0); \
raise GotoError('eol2d')  # python does not do goto. we are sorry.
\
badBlack2d: \
unexpected("BlackTable", a0); \
raise GotoError('eol2d')  # python does not do goto. we are sorry.
\
badWhite2d: \
unexpected("WhiteTable", a0); \
raise GotoError('eol2d')  # python does not do goto. we are sorry.
\
eof2d: \
prematureEOF(a0); \
CLEANUP_RUNS(); \
raise GotoError('eoflab')  # python does not do goto. we are sorry.
\
\
\
if RunLength:
    { \
if RunLength + a0 < lastx:
    { \
# expect a final V0
\
NeedBits8(1,eof2d); \
if not GetBits(1):
    \
raise GotoError('badMain2d')  # python does not do goto. we are sorry.
\
ClrBits(1); \
\
SETVAL(0); \
\
eol2d: \
CLEANUP_RUNS(); \
while 0:
    pass  # TODO(snake): port the rest of this
    # #endif /* _FAX3_ */
