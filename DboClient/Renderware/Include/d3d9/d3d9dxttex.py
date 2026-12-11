# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d9/d3d9dxttex.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/d3d9/d3d9dxttex.c` (3377 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9dxttex.c                                                  *
# *
# Purpose :                                                               *
# *

#
# Includes

# D3D9 Libraries
import d3d9  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from babinary import *  # noqa: F403 (it is fine)
from baimras import *  # noqa: F403 (it is fine)
from baresamp import *  # noqa: F403 (it is fine)

from osintf import *  # noqa: F403 (it is fine)

from drvfns import *  # noqa: F403 (it is fine)
from d3d9device import *  # noqa: F403 (it is fine)
from d3d9raster import *  # noqa: F403 (it is fine)
from d3d9convrt import *  # noqa: F403 (it is fine)

from dds import *  # noqa: F403 (it is fine)

from d3d9dxttex import *  # noqa: F403 (it is fine)

#
# Defines
rwSEARCHPATH_SEPARATOR = ';' /* Borrowed from baimage.c */

#
# Globals (across program)

def RwFexist(name) -> "RwBool": ...
#
# Local (static) types

DXTColBlock = struct DXTColBlock
@dataclass  # was a struct
class DXTColBlock:
    self.col0: "RwUInt16" = None
    self.col1: "RwUInt16" = None

    # no bit fields - use bytes
    self.row = [None] * 4  # was RwUInt8[4]

DXTAlphaBlockExplicit = struct DXTAlphaBlockExplicit
@dataclass  # was a struct
class DXTAlphaBlockExplicit:
    self.row = [None] * 4  # was RwUInt16[4]

DXTAlphaBlock3BitLinear = struct DXTAlphaBlock3BitLinear
@dataclass  # was a struct
class DXTAlphaBlock3BitLinear:
    self.alpha0: "RwUInt8" = None
    self.alpha1: "RwUInt8" = None

    self.stuff = [None] * 6  # was RwUInt8[6]

# use cast to struct instead of RGBA_MAKE as struct is much
Color8888 = struct Color8888
@dataclass  # was a struct
class Color8888:
    self.r: "RwUInt8" = None
    /* change the order of names to change the */
    self.g: "RwUInt8" = None
    /* order of the output ARGB or BGRA, etc...*/
    self.b: "RwUInt8" = None
    /* Last one is MSB, 1st is LSB.*/
    self.a: "RwUInt8" = None

Color565 = struct Color565
@dataclass  # was a struct
class Color565:
    unsigned nBlue : 5
    /* order of names changes*/
    unsigned nGreen : 6
    /* byte order of output to 32 bit */
    unsigned nRed : 5

#
# Local (static) variables

#
# GetColorBlockColorsDXT1
#
# On entry   :
# On exit    :   TRUE if the block has a transparent color
RwBool: "__inline" = None
def GetColorBlockColorsDXT1(pBlock, col_0, col_1, col_2, col_3, wrd):
    hasAlpha = False

    # There are 4 methods to use - see the Time_ functions.
    # 1st = shift = does normal approach per byte for color comps
    # 2nd = use freak variable bit field color565 for component extraction
    # 3rd = use super-freak RwUInt32 adds BEFORE shifting the color components
    # This lets you do only 1 add per color instead of 3 RwUInt8 adds and
    # might be faster
    # Call RunTimingSession() to run each of them & output result to txt file

    # freak variable bit structure method
    # normal math
    # This method is fastest
    pCol: "Color565" = None

    RWFUNCTION(RWSTRING("GetColorBlockColorsDXT1"))

    pCol = (const Color565 *) & (pBlock.col0 )

    col_0.a = 0xff
    col_0.r = pCol.nRed
    col_0.r <<= 3
    /* shift to full precision */
    col_0.g = pCol.nGreen
    col_0.g <<= 2
    col_0.b = pCol.nBlue
    col_0.b <<= 3

    pCol = (const Color565 *) & (pBlock.col1 )
    col_1.a = 0xff
    col_1.r = pCol.nRed
    col_1.r <<= 3
    /* shift to full precision */
    col_1.g = pCol.nGreen
    col_1.g <<= 2
    col_1.b = pCol.nBlue
    col_1.b <<= 3


    if pBlock.col0 > pBlock.col1:
        # Four-color block: derive the other two colors.
        # 00 = color_0, 01 = color_1, 10 = color_2, 11 = color_3
        # These two bit codes correspond to the 2-bit fields
        # stored in the 64-bit block.

        *wrd = (col_0.r * 2 + col_1.r )/3
        # no +1 for rounding
        # as bits have been shifted to 888
        col_2.r = (RwUInt8)*wrd

        *wrd = (col_0.g * 2 + col_1.g )/3
        col_2.g = (RwUInt8)*wrd

        *wrd = (col_0.b * 2 + col_1.b )/3
        col_2.b = (RwUInt8)*wrd
        col_2.a = 0xff

        *wrd = (col_0.r + col_1.r *2 )/3
        col_3.r = (RwUInt8)*wrd

        *wrd = (col_0.g + col_1.g *2 )/3
        col_3.g = (RwUInt8)*wrd

        *wrd = (col_0.b + col_1.b *2 )/3
        col_3.b = (RwUInt8)*wrd
        col_3.a = 0xff
    else:
        # Three-color block: derive the other color.
        # 00 = color_0,  01 = color_1,  10 = color_2,
        # 11 = transparent.
        # These two bit codes correspond to the 2-bit fields
        # stored in the 64-bit block.

        # explicit for each component, unlike some refrasts...

        *wrd = (col_0.r + col_1.r )/2
        col_2.r = (RwUInt8)*wrd
        *wrd = (col_0.g + col_1.g )/2
        col_2.g = (RwUInt8)*wrd
        *wrd = (col_0.b + col_1.b )/2
        col_2.b = (RwUInt8)*wrd
        col_2.a = 0xff

        col_3.r = 0x00
        /* black color to indicate alpha */
        col_3.g = 0x00
        col_3.b = 0x00
        col_3.a = 0x00

        hasAlpha = True

    RWRETURN(hasAlpha)

#
# GetColorBlockColors
#
# On entry   :
# On exit    :
void: "__inline" = None
def GetColorBlockColors(pBlock, col_0, col_1, col_2, col_3, wrd):
    # There are 4 methods to use - see the Time_ functions.
    # 1st = shift = does normal approach per byte for color comps
    # 2nd = use freak variable bit field color565 for component extraction
    # 3rd = use super-freak RwUInt32 adds BEFORE shifting the color components
    # This lets you do only 1 add per color instead of 3 RwUInt8 adds and
    # might be faster
    # Call RunTimingSession() to run each of them & output result to txt file

    # freak variable bit structure method
    # normal math
    # This method is fastest
    pCol: "Color565" = None

    RWFUNCTION(RWSTRING("GetColorBlockColors"))

    pCol = (const Color565 *) & (pBlock.col0 )

    col_0.a = 0xff
    col_0.r = pCol.nRed
    col_0.r <<= 3
    /* shift to full precision */
    col_0.g = pCol.nGreen
    col_0.g <<= 2
    col_0.b = pCol.nBlue
    col_0.b <<= 3

    pCol = (const Color565 *) & (pBlock.col1 )
    col_1.a = 0xff
    col_1.r = pCol.nRed
    col_1.r <<= 3
    /* shift to full precision */
    col_1.g = pCol.nGreen
    col_1.g <<= 2
    col_1.b = pCol.nBlue
    col_1.b <<= 3

    if pBlock.col0 > pBlock.col1:
        # Four-color block: derive the other two colors.
        # 00 = color_0, 01 = color_1, 10 = color_2, 11 = color_3
        # These two bit codes correspond to the 2-bit fields
        # stored in the 64-bit block.

        *wrd = (col_0.r * 2 + col_1.r )/3
        # no +1 for rounding
        # as bits have been shifted to 888
        col_2.r = (RwUInt8)*wrd

        *wrd = (col_0.g * 2 + col_1.g )/3
        col_2.g = (RwUInt8)*wrd

        *wrd = (col_0.b * 2 + col_1.b )/3
        col_2.b = (RwUInt8)*wrd
        col_2.a = 0xff

        *wrd = (col_0.r + col_1.r *2 )/3
        col_3.r = (RwUInt8)*wrd

        *wrd = (col_0.g + col_1.g *2 )/3
        col_3.g = (RwUInt8)*wrd

        *wrd = (col_0.b + col_1.b *2 )/3
        col_3.b = (RwUInt8)*wrd
        col_3.a = 0xff
    else:
        # Three-color block: derive the other color.
        # 00 = color_0,  01 = color_1,  10 = color_2,
        # 11 = transparent.
        # These two bit codes correspond to the 2-bit fields
        # stored in the 64-bit block.

        # explicit for each component, unlike some refrasts...

        *wrd = (col_0.r + col_1.r )/2
        col_2.r = (RwUInt8)*wrd
        *wrd = (col_0.g + col_1.g )/2
        col_2.g = (RwUInt8)*wrd
        *wrd = (col_0.b + col_1.b )/2
        col_2.b = (RwUInt8)*wrd
        col_2.a = 0xff

        col_3.r = 0x00
        /* random color to indicate alpha */
        col_3.g = 0xff
        col_3.b = 0xff
        col_3.a = 0x00

    RWRETURNVOID()

#
# DecodeColorBlockCheckColor3
#
# On entry   :
# On exit    :   TRUE if it use the 3rd color
RwBool: "__inline" = None
def DecodeColorBlockCheckColor3(pImPos, pColorBlock, width, col_0, col_1, col_2, col_3):
    # width is width of image in pixels
    RwInt32 r,n
    usedThird = False

    RWFUNCTION(RWSTRING("DecodeColorBlockCheckColor3"))

    # r steps through lines in y
    while True:  # was: for(r=0; r < 4; ++r, pImPos += width-4)  TODO(snake): figure out what this loop does
        /* no width*4 as RwUInt32 ptr inc will *4 */
        bits = pColorBlock.row[r]

        # width * 4 bytes per pixel per line
        # each j dxtc row is 4 lines of pixels

        # pImPos = (RwUInt32*)((RwUInt32)pBase + i*16 + (r+j*4) * m_nWidth * 4 );

        # n steps through pixels
        for n in range(0, 4):
            match bits & 0x3:
                case 0:
                    *pImPos = *col_0
                pImPos += 1
                /* increment to next RwUInt32 */
                break
                case 1:
                    *pImPos = *col_1
                pImPos += 1
                break
                case 2:
                    *pImPos = *col_2
                pImPos += 1
                break
                case 3:
                    usedThird = True
                *pImPos = *col_3
                pImPos += 1
                break
                case _:
                    pImPos += 1
                break

            bits >>= 2

    RWRETURN(usedThird)

#
# DecodeColorBlock
#
# On entry   :
# On exit    :
void: "__inline" = None
def DecodeColorBlock(pImPos, pColorBlock, width, col_0, col_1, col_2, col_3):
    # width is width of image in pixels
    RwInt32 r,n

    RWFUNCTION(RWSTRING("DecodeColorBlock"))

    # r steps through lines in y
    while True:  # was: for(r=0; r < 4; ++r, pImPos += width-4)  TODO(snake): figure out what this loop does
        /* no width*4 as RwUInt32 ptr inc will *4 */
        bits = pColorBlock.row[r]

        # width * 4 bytes per pixel per line
        # each j dxtc row is 4 lines of pixels

        # pImPos = (RwUInt32*)((RwUInt32)pBase + i*16 + (r+j*4) * m_nWidth * 4 );

        # n steps through pixels
        for n in range(0, 4):
            match bits & 0x3:
                case 0:
                    *pImPos = *col_0
                pImPos += 1
                /* increment to next RwUInt32 */
                break
                case 1:
                    *pImPos = *col_1
                pImPos += 1
                break
                case 2:
                    *pImPos = *col_2
                pImPos += 1
                break
                case 3:
                    *pImPos = *col_3
                pImPos += 1
                break
                case _:
                    pImPos += 1
                break

            bits >>= 2

    RWRETURNVOID()

#
# DXT1BlockHasAlpha
#
# On entry   :
# On exit    :
RwBool: "__inline" = None
def DXT1BlockHasAlpha(pColorBlock):
    # width is width of image in pixels
    RwInt32 r,n

    RWFUNCTION(RWSTRING("DXT1BlockHasAlpha"))

    # r steps through lines in y
    for r in range(0, 4):
        bits = pColorBlock.row[r]

        # n steps through pixels
        for n in range(0, 4):
            if (bits & 0x3) == 0x3:
                # this color is the only one with non-255 alpha
                RWRETURN(True)

            bits >>= 2

    RWRETURN(False)

#
# DXT1BlockNonSquareHasAlpha
#
# On entry   :
# On exit    :
RwBool: "__inline" = None
def DXT1BlockNonSquareHasAlpha(pColorBlock, width, height):
    # width is width of image in pixels
    RwInt32 r,n

    RWFUNCTION(RWSTRING("DXT1BlockNonSquareHasAlpha"))

    # r steps through lines in y
    for r in range(0, height):
        bits = pColorBlock.row[r]

        # n steps through pixels
        for n in range(0, width):
            if (bits & 0x3) == 0x3:
                # this color is the only one with non-255 alpha
                RWRETURN(True)

            bits >>= 2

    RWRETURN(False)

#
# DecodeAlphaExplicit
#
# On entry   :
# On exit    :
void: "__inline" = None
def DecodeAlphaExplicit(pImPos, pAlphaBlock, width, alphazero):
    # alphazero is a bit mask that when & with the image color
    # will zero the alpha bits, so if the image DWORDs  are
    # ARGB then alphazero will be 0x00ffffff or if
    # RGBA then alphazero will be 0xffffff00
    # alphazero constructed automaticaly from field order of Color8888 structure

    # decodes to 32 bit format only
    RwInt32 row, pix

    wrd: "RwUInt16" = None

    col: "Color8888" = None

    RWFUNCTION(RWSTRING("DecodeAlphaExplicit"))

    col.r = col.g = col.b = 0

    while True:  # was: for(row=0; row < 4; ++row, pImPos += width-4)  TODO(snake): figure out what this loop does
        # pImPow += pImPos += width-4 moves to next row down

        wrd = pAlphaBlock.row[ row ]

        for pix in range(0, 4):
            # zero the alpha bits of image pixel
            *pImPos &= alphazero

            col.a = wrd & 0x000f
            /* get only low 4 bits */
            # col.a <<= 4;                // shift to full byte precision
            # NOTE:  with just a << 4 you'll never have alpha
            # of 0xff,  0xf0 is max so pure shift doesn't quite
            # cover full alpha range.
            # It's much cheaper than divide & scale though.
            # To correct for this, and get 0xff for max alpha,
            # or the low bits back in after left shifting
            col.a = col.a | (col.a << 4 ); /* This allows max 4 bit alpha to be 0xff alpha */
            # in final image, and is crude approach to full
            # range scale

            *pImPos |= *((RwUInt32*)&col); /* or the bits into the prev. nulled alpha */

            wrd >>= 4
            /* move next bits to lowest 4 */

            pImPos += 1
            /* move to next pixel in the row */


    RWRETURNVOID()

#
# DecodeAlpha3BitLinear
#
# On entry   :
# On exit    :
void: "__inline" = None
def DecodeAlpha3BitLinear(pImPos, pAlphaBlock, width, alphazero):
    mask = 0x00000007
    /* bits = 00 00 01 11 */

    RwUInt8 gBits[4][4]
    gAlphas = [None] * 8  # was RwUInt16[8]
    RwUInt8 gACol[4][4]
    bits: "RwUInt32" = None
    RwInt32 row, pix

    RWFUNCTION(RWSTRING("DecodeAlpha3BitLinear"))

    gAlphas[0] = pAlphaBlock.alpha0
    gAlphas[1] = pAlphaBlock.alpha1

    # 8-alpha or 6-alpha block?
    if gAlphas[0] > gAlphas[1]:
        # 8-alpha block:  derive the other 6 alphas.
        # 000 = alpha_0, 001 = alpha_1, others are interpolated

        gAlphas[2] = ( 6 * gAlphas[0] + gAlphas[1]) / 7; /* bit code 010 */
        gAlphas[3] = ( 5 * gAlphas[0] + 2 * gAlphas[1]) / 7; /* Bit code 011 */
        gAlphas[4] = ( 4 * gAlphas[0] + 3 * gAlphas[1]) / 7; /* Bit code 100 */
        gAlphas[5] = ( 3 * gAlphas[0] + 4 * gAlphas[1]) / 7; /* Bit code 101 */
        gAlphas[6] = ( 2 * gAlphas[0] + 5 * gAlphas[1]) / 7; /* Bit code 110 */
        gAlphas[7] = ( gAlphas[0] + 6 * gAlphas[1]) / 7; /* Bit code 111 */
    else:
        # 6-alpha block:  derive the other alphas.
        # 000 = alpha_0, 001 = alpha_1, others are interpolated

        gAlphas[2] = (4 * gAlphas[0] + gAlphas[1]) / 5; /* Bit code 010 */
        gAlphas[3] = (3 * gAlphas[0] + 2 * gAlphas[1]) / 5; /* Bit code 011 */
        gAlphas[4] = (2 * gAlphas[0] + 3 * gAlphas[1]) / 5; /* Bit code 100 */
        gAlphas[5] = ( gAlphas[0] + 4 * gAlphas[1]) / 5; /* Bit code 101 */
        gAlphas[6] = 0
        /* Bit code 110 */
        gAlphas[7] = 255
        /* Bit code 111 */

    # Decode 3-bit fields into array of 16 BYTES with same value

    # first two rows of 4 pixels each:
    # pRows = (Alpha3BitRows*) & ( pAlphaBlock->stuff[0] );

    bits = *( (const RwUInt32 *) & ( pAlphaBlock.stuff[0] ))

    gBits[0][0] = ( bits & mask )
    bits >>= 3
    gBits[0][1] = ( bits & mask )
    bits >>= 3
    gBits[0][2] = ( bits & mask )
    bits >>= 3
    gBits[0][3] = ( bits & mask )
    bits >>= 3
    gBits[1][0] = ( bits & mask )
    bits >>= 3
    gBits[1][1] = ( bits & mask )
    bits >>= 3
    gBits[1][2] = ( bits & mask )
    bits >>= 3
    gBits[1][3] = ( bits & mask )

    # now for last two rows:

    bits = *( (const RwUInt32 *) & ( pAlphaBlock.stuff[3] )); /* last 3 bytes */

    gBits[2][0] = ( bits & mask )
    bits >>= 3
    gBits[2][1] = ( bits & mask )
    bits >>= 3
    gBits[2][2] = ( bits & mask )
    bits >>= 3
    gBits[2][3] = ( bits & mask )
    bits >>= 3
    gBits[3][0] = ( bits & mask )
    bits >>= 3
    gBits[3][1] = ( bits & mask )
    bits >>= 3
    gBits[3][2] = ( bits & mask )
    bits >>= 3
    gBits[3][3] = ( bits & mask )

    # decode the codes into alpha values
    for row in range(0, 4):
        for pix in range(0, 4):
            gACol[row][pix] = gAlphas[ gBits[row][pix] ]

    # Write out alpha values to the image bits
    while True:  # was: for(row=0; row < 4; ++row, pImPos += width-4)  TODO(snake): figure out what this loop does
        # pImPow += pImPos += width-4 moves to next row down

        for pix in range(0, 4):
            # zero the alpha bits of image pixel
            *pImPos &= alphazero

            *pImPos |= (gACol[row][pix]) << 24; /* or the bits into the prev. nulled alpha */
            pImPos += 1

    RWRETURNVOID()

#
# _rwD3D9DecompressDXT1
#
# On entry   :
# On exit    :   TRUE is there is any transparent color
RwBool
_rwD3D9DecompressDXT1(RwInt32 width, RwInt32 height, RwUInt32 *destPixels, const RwUInt16 *srcPixels)
    # This was hacked up pretty quick & slopily
    # decompresses to 32 bit format 0xARGB
    xblocks = width / 4
    yblocks = height / 4

    pBase = destPixels
    pImPos = pBase
    /* pos in decompressed data */


    pBlock: "DXTColBlock" = None

    Color8888 col_0, col_1, col_2, col_3

    wrd: "RwUInt16" = None

    RwInt32 i, j

    hasAlpha = False

    # #if (0)  (preprocessor? i barely know her)
    pPos = srcPixels
    /* pos in compressed data */
    # #endif /* (0) */

    RWFUNCTION(RWSTRING("_rwD3D9DecompressDXT1"))

    for j in range(0, yblocks):
        # 8 bytes per block
        pBlock = ( srcPixels + j * xblocks * 8 )

        while True:  # was: for(i=0; i < xblocks; ++i, pBlock++)  TODO(snake): figure out what this loop does
            # inline func:
            hasAlphaBlock = GetColorBlockColorsDXT1(pBlock, col_0, col_1, col_2, col_3, wrd)

            # now decode the color block into the bitmap bits inline func:
            pImPos = (pBase + i*16 + (j*4) * width * 4 )

            if hasAlphaBlock:
                hasAlpha |= DecodeColorBlockCheckColor3(pImPos, pBlock, width, (RwUInt32 *)&col_0, (RwUInt32 *)&col_1, (RwUInt32 *)&col_2, (RwUInt32 *)&col_3 )
            else:
                DecodeColorBlock(pImPos, pBlock, width, (RwUInt32 *)&col_0, (RwUInt32 *)&col_1, (RwUInt32 *)&col_2, (RwUInt32 *)&col_3 )

            # Set to RGB test pattern
            # pImPos = (RwUInt32*)((RwUInt32)pBase + i*4 + j*m_nWidth*4);
            # pImPos = ((i*4) << 16) | ((j*4) << 8 ) | ( (63-i)*4 );

            # checkerboard of only col_0 and col_1 basis colors:
            # pImPos = (RwUInt32*)((RwUInt32)pBase + i*8 + j*m_nWidth*8);
            # pImPos = *((RwUInt32*)&col_0);
            # pImPos += 1 + m_nWidth;
            # pImPos = *((RwUInt32*)&col_1);

    RWRETURN(hasAlpha)

#
# _rwD3D9DecompressDXT3
#
# On entry   :
# On exit    :
void
_rwD3D9DecompressDXT3(RwInt32 width, RwInt32 height, RwUInt32 *destPixels, const RwUInt16 *srcPixels)
    xblocks = width / 4
    yblocks = height / 4

    pBase = destPixels
    pImPos = pBase
    /* pos in decompressed data */

    pBlock: "DXTColBlock" = None
    pAlphaBlock: "DXTAlphaBlockExplicit" = None

    Color8888 col_0, col_1, col_2, col_3
    alphazero: "RwUInt32" = None

    wrd: "RwUInt16" = None

    RwInt32 i,j

    # #if (0)
    pPos = srcPixels
    /* pos in compressed data */
    # #endif /* (0) */

    RWFUNCTION(RWSTRING("_rwD3D9DecompressDXT3"))

    # fill alphazero with appropriate value to zero out alpha when
    # alphazero is ANDed with the image color 32 bit RwUInt32:
    col_0.a = 0
    col_0.r = col_0.g = col_0.b = 0xff
    alphazero = *((RwUInt32*) col_0)

    for j in range(0, yblocks):
        # 8 bytes per block
        # 1 block for alpha, 1 block for color
        pBlock = ( srcPixels + j * xblocks * 16 )

        while True:  # was: for(i=0; i < xblocks; ++i, ++pBlock)  TODO(snake): figure out what this loop does
            # inline
            # Get alpha block

            pAlphaBlock = pBlock

            # inline func:
            # Get color block & colors
            pBlock += 1

            GetColorBlockColors( pBlock, col_0, col_1, col_2, col_3, wrd)

            # Decode the color block into the bitmap bits
            # inline func:

            pImPos = (pBase + i*16 + (j*4) * width * 4 )


            DecodeColorBlock(pImPos, pBlock, width, (RwUInt32 *)&col_0, (RwUInt32 *)&col_1, (RwUInt32 *)&col_2, (RwUInt32 *)&col_3 )

            # Overwrite the previous alpha bits with the alpha block
            # info
            # inline func:
            DecodeAlphaExplicit( pImPos, pAlphaBlock, width, alphazero )

    RWRETURNVOID()

#
# _rwD3D9DecompressDXT5
#
# On entry   :
# On exit    :
void
_rwD3D9DecompressDXT5(RwInt32 width, RwInt32 height, RwUInt32 *destPixels, const RwUInt16 *srcPixels)
    xblocks = width / 4
    yblocks = height / 4

    pBase = destPixels
    pImPos = pBase
    /* pos in decompressed data */

    pBlock: "DXTColBlock" = None
    pAlphaBlock: "DXTAlphaBlock3BitLinear" = None

    Color8888 col_0, col_1, col_2, col_3
    alphazero: "RwUInt32" = None

    wrd: "RwUInt16" = None

    RwInt32 i,j

    # #if (0)
    pPos = srcPixels
    /* pos in compressed data */
    # #endif /* (0) */

    RWFUNCTION(RWSTRING("_rwD3D9DecompressDXT5"))

    # fill alphazero with appropriate value to zero out alpha when
    # alphazero is ANDed with the image color 32 bit RwUInt32:
    col_0.a = 0
    col_0.r = col_0.g = col_0.b = 0xff

    alphazero = *((RwUInt32*) col_0)

    for j in range(0, yblocks):
        # 8 bytes per block
        # 1 block for alpha, 1 block for color
        pBlock = ( srcPixels + j * xblocks * 16 )

        while True:  # was: for(i=0; i < xblocks; ++i, ++pBlock)  TODO(snake): figure out what this loop does
            # inline
            # Get alpha block

            pAlphaBlock = pBlock

            # inline func:
            # Get color block & colors
            pBlock += 1

            GetColorBlockColors( pBlock, col_0, col_1, col_2, col_3, wrd)

            # Decode the color block into the bitmap bits
            # inline func:

            pImPos = (pBase + i*16 + (j*4) * width * 4 )

            DecodeColorBlock(pImPos, pBlock, width, (RwUInt32 *)&col_0, (RwUInt32 *)&col_1, (RwUInt32 *)&col_2, (RwUInt32 *)&col_3 )

            # Overwrite the previous alpha bits with the alpha block
            # info
            DecodeAlpha3BitLinear( pImPos, pAlphaBlock, width, alphazero)

    RWRETURNVOID()

#
# D3D9RasterDXT1HasAlpha
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D9RasterDXT1HasAlpha(raster):
    numMipLevels: "RwInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("D3D9RasterDXT1HasAlpha"))

    # Load the surfaces
    numMipLevels = RwRasterGetNumLevels(raster)
    for i in range(0, numMipLevels):
        squareBlocks = True
        RwInt32 sizeblockX, sizeblockY, totalBlocks
        pixels: "DXTColBlock" = None

        pixels = RwRasterLock(raster, i, rwRASTERLOCKREAD)
        RWASSERT(None != pixels)

        if raster.width < 4:
            sizeblockX = raster.width
            totalBlocks = 1

            squareBlocks = False
        else:
            sizeblockX = 4
            totalBlocks = raster.width / 4

        if raster.height < 4:
            sizeblockY = raster.height

            squareBlocks = False
        else:
            sizeblockY = 4
            totalBlocks *= raster.height / 4

        if squareBlocks:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                #
                # If the first color is greater than the second, it implies that
                # only opaque texels are defined
                if not (pixels.col0 > pixels.col1) and /* but not all of those have non-opaque alpha */ DXT1BlockHasAlpha(pixels):
                    RwRasterUnlock(raster)

                    RWRETURN(True)

                pixels += 1
            while totalBlocks -= 1:
                pass  # TODO(snake): port the rest of this
            else:
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    #
                    # If the first color is greater than the second, it implies that
                    # only opaque texels are defined
                    if not (pixels.col0 > pixels.col1) and /* but not all of those have non-opaque alpha */ DXT1BlockNonSquareHasAlpha(pixels, sizeblockX, sizeblockY):
                        RwRasterUnlock(raster)

                        RWRETURN(True)

                    pixels += 1
                while totalBlocks -= 1:
                    pass  # TODO(snake): port the rest of this

            RwRasterUnlock(raster)

    RWRETURN(False)


#
# D3D9RasterGetSize
#
# Description: Gets the size of a rasters mip level, the raster must not be
# locked.
#
# On entry   : raster - The locked raster.
# : mipLevel - The mip level to get the size for.
# On exit    : The size of the mip level in bytes.
RwUInt32: "static" = None
def D3D9RasterGetSize(raster, mipLevel):
    RwUInt32 blocksX, blocksY, totalBlocks
    RwUInt32 width, height
    RwUInt32 shift, size
    rasExt: "_rwD3D9RasterExt" = None

    RWFUNCTION(RWSTRING("D3D9RasterGetSize"))

    rasExt = RASTEREXTFROMRASTER(raster)

    # Calc mip level size
    width = raster.width >> mipLevel
    height = raster.height >> mipLevel

    # Clamp width and height to 1
    width = ((0 == width) ? 1 : width)
    height = ((0 == height) ? 1 : height)

    # Is the raster a DXT compressed format
    if 0 == rasExt.compressed:
        size = width * height * (raster.depth >> 3)

        RWRETURN(size)
    else:
        # A DXT compressed format
        if D3DFMT_DXT1 == rasExt.d3dFormat:
            shift = 3
            /* 64Bits / 8 = 8. 2^3 = 8 */
        else:
            shift = 4
            /* 128Bits / 8 = 16. 2^4 = 16 */

        blocksX = width >> 2
        blocksY = height >> 2

        blocksX = ((0 == blocksX) ? 1 : blocksX)
        blocksY = ((0 == blocksY) ? 1 : blocksY)

        totalBlocks = blocksX * blocksY

        size = totalBlocks << shift
        RWASSERT(8 <= size)

        RWRETURN(size)

    RWRETURN(-1)
#
# \ingroup rwrasterd3d9
# \ref RwD3D9RasterStreamReadDDS creates an \ref RwRaster from a DDS stored in
# the open stream argument. This function currently supports all different flavors
# of DDS files, including DXT compressed textures, cube textures and mipmaps.
#
# If you try to load a raster with a format not supported by the video
# card drivers, RenderWare for Direct3D9 will automatically convert the
# texture to the most suitable raster format. However, there is no conversion of
# cubemap textures.
#
# For more information on DDS files, DXT compressed textures and cube textures,
# see the Direct3D9 SDK documentation.
#
# \param stream   \ref RwStream where the DDS file is stored.
#
# \return The \ref RwRaster on success or a NULL pointer on error.
#
# \see RwD3D9DDSTextureRead
# \see RwTextureRead
RwRaster *
def RwD3D9RasterStreamReadDDS(stream):
    hr: "HRESULT" = None
    raster: "RwRaster" = None
    rasExt: "_rwD3D9RasterExt" = None
    magic: "RwUInt32" = None
    header: "DDS_HEADER" = None
    mipMapped: "RwInt32" = None
    numMipLevels: "RwInt32" = None
    size: "RwUInt32" = None
    i: "RwInt32" = None
    cubeTexture: "RwBool" = None
    convert: "RwBool" = None
    #@{ Jaewon 20041108
    # 3d texture support
    volumeTexture: "RwBool" = None
    #@} Jaewon

    RWAPIFUNCTION(RWSTRING("RwD3D9RasterStreamReadDDS"))

    #@{ Jaewon 20041108
    # 3d texture support
    volumeTexture = False
    #@} Jaewon
    raster = None
    cubeTexture = False
    convert = False

    size = len(RwUInt32)
    if RwStreamRead(stream, (void *)&magic, size) != size:
        RWRETURN(None)

    # Check it's a "DDS " file
    if 0x20534444 != magic:
        RWRETURN(None)

    # Read the header
    size = len(DDS_HEADER)
    if RwStreamRead(stream, (void *)&header, size) != size:
        RWRETURN(None)

    # Is it a texture ?
    if not (header.dwHeaderFlags & DDS_HEADER_FLAGS_TEXTURE):
        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "This is not a texture")
        RWRETURN(None)

    # Is this texture mipmapped?
    mipMapped = header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP ? rwRASTERFORMATMIPMAP : 0

    # Is this a cube texture
    cubeTexture = ( (header.dwSurfaceFlags & DDS_SURFACE_FLAGS_CUBEMAP) != 0 and (header.dwCubemapFlags & DDS_CUBEMAP_ALLFACES) != 0 )

    #@{ Jaewon 20041108
    # 3d texture support
    # Is this a volume texture
    if header.dwHeaderFlags & DDS_HEADER_FLAGS_VOLUME:
        volumeTexture = True
    #@} Jaewon

    # Handle DXT1-5 format DDS files
    if DDS_FOURCC == header.ddspf.dwFlags:
        #@{ Jaewon 20041108
        # 3d texture support
        if volumeTexture:
            convert = (_rwD3D9CheckValidVolumeTextureFormat(header.ddspf.dwFourCC) == False)

            if convert:
                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                RWRETURN(None)
        else:
            #@} Jaewon
            if cubeTexture:
                convert = (_rwD3D9CheckValidCubeTextureFormat(header.ddspf.dwFourCC) == False)

                if convert:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                    RWRETURN(None)
        else:
            convert = (_rwD3D9CheckValidTextureFormat(header.ddspf.dwFourCC) == False)

        if not convert:
            levels: "RwUInt32" = None

            # Create a raster
            raster = RwRasterCreate(header.dwWidth, header.dwHeight, 0, rwRASTERTYPETEXTURE | rwRASTERDONTALLOCATE | mipMapped)

            if None == raster:
                RWRETURN(None)

            # Remove the rwRASTERDONTALLOCATE flag so it will get destroyed
            raster.cFlags &= ~rwRASTERDONTALLOCATE

            rasExt = RASTEREXTFROMRASTER(raster)

            # Find the surface format
            rasExt.d3dFormat = header.ddspf.dwFourCC

            # is it compressed?
            if rasExt.d3dFormat >= D3DFMT_DXT1 and rasExt.d3dFormat <= D3DFMT_DXT5:
                rasExt.compressed = True
            else:
                rasExt.compressed = False

            # Create the texture, if mipped 0 gets all the mip levels
            #@{ Jaewon 20041108
            # 3d texture support
            if volumeTexture:
                if _RwD3D9DeviceCaps.VolumeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT | D3DPTFILTERCAPS_MIPFLINEAR):
                    levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )
                else:
                    # #ifdef RWDEBUG
                    if header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture mip-mapping not supported")
                    # #endif

                    levels = 1

                rasExt.cube = True+1

                hr = DXCHECK(IDirect3DDevice9_CreateVolumeTexture(_RwD3DDevice, header.dwWidth, header.dwHeight, header.dwDepth, levels, 0, rasExt.d3dFormat, D3DPOOL_MANAGED, (LPDIRECT3DVOLUMETEXTURE9 *)&(rasExt.texture), None))
            else:
                #@} Jaewon
                if cubeTexture:
                    if _RwD3D9DeviceCaps.CubeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT | D3DPTFILTERCAPS_MIPFLINEAR):
                        levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )
                    else:
                        # #ifdef RWDEBUG
                        if header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP:
                            RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture mip-mapping not supported")
                        # #endif

                        levels = 1

                    rasExt.cube = True

                    hr = DXCHECK(IDirect3DDevice9_CreateCubeTexture(_RwD3DDevice, raster.width, levels, 0, rasExt.d3dFormat, D3DPOOL_MANAGED, (LPDIRECT3DCUBETEXTURE9 *)&(rasExt.texture), None))
            else:
                levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )

                hr = DXCHECK(IDirect3DDevice9_CreateTexture(_RwD3DDevice, raster.width, raster.height, levels, 0, rasExt.d3dFormat, D3DPOOL_MANAGED, &(rasExt.texture), None))

            if FAILED(hr):
                RWRETURN(None)
            else:
                # #if defined(RWDEBUG)
                NumTextureRasters += 1
                # #endif /* defined(RWDEBUG) */
    elif DDS_RGB == header.ddspf.dwFlags:
        d3dFormat = 0

        #@{ Jaewon 20041108
        # 3d texture support
        if volumeTexture:
            rasFormat = rwRASTERFORMATDEFAULT

            if header.ddspf.dwRGBBitCount == 24:
                d3dFormat = D3DFMT_R8G8B8

                if _rwD3D9CheckValidVolumeTextureFormat(D3DFMT_R8G8B8):
                    rasFormat = rwRASTERFORMAT888
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                    RWRETURN(None)
            elif 0x00ff0000 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_X8R8G8B8

                if _rwD3D9CheckValidVolumeTextureFormat(D3DFMT_X8R8G8B8):
                    rasFormat = rwRASTERFORMAT888
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                    RWRETURN(None)
            elif 0x0000f800 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_R5G6B5

                if _rwD3D9CheckValidVolumeTextureFormat(D3DFMT_R5G6B5):
                    rasFormat = rwRASTERFORMAT565
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                    RWRETURN(None)
            else:
                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                RWRETURN(None)

            if not convert:
                RwUInt32 width, height

                RWASSERT(rwRASTERFORMATDEFAULT != rasFormat)

                # Check size
                width = header.dwWidth
                height = header.dwHeight

                _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | rasFormat | mipMapped)

                if header.dwWidth != width or header.dwHeight != height:
                    RWRETURN(None)
                else:
                    raster = RwRasterCreate(header.dwWidth, header.dwHeight, 0, rwRASTERTYPETEXTURE | rwRASTERDONTALLOCATE | rasFormat | mipMapped)

                    if None == raster:
                        RWRETURN(None)
                    else:
                        levels: "RwUInt32" = None

                        rasExt = RASTEREXTFROMRASTER(raster)

                        rasExt.cube = True+1

                        if _RwD3D9DeviceCaps.VolumeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT | D3DPTFILTERCAPS_MIPFLINEAR):
                            levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )
                        else:
                            # #ifdef RWDEBUG
                            if header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP:
                                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture mip-mapping not supported")
                            # #endif

                            levels = 1

                        hr = DXCHECK( IDirect3DDevice9_CreateVolumeTexture(_RwD3DDevice, header.dwWidth, header.dwHeight, header.dwDepth, levels, 0, d3dFormat, D3DPOOL_MANAGED, (LPDIRECT3DVOLUMETEXTURE9 *) &(rasExt.texture), None))
                        if FAILED(hr):
                            RWRETURN(None)

                        # Remove the rwRASTERDONTALLOCATE flag so it will get destroyed
                        raster.cFlags &= ~rwRASTERDONTALLOCATE

                        rasExt.d3dFormat = d3dFormat

                        # #if defined(RWDEBUG)
                        NumTextureRasters += 1
                        # #endif /* defined(RWDEBUG) */
        else:
            #@} Jaewon
            if cubeTexture:
                rasFormat = rwRASTERFORMATDEFAULT

                if header.ddspf.dwRGBBitCount == 24:
                    d3dFormat = D3DFMT_R8G8B8

                    if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_R8G8B8):
                        rasFormat = rwRASTERFORMAT888
                    else:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                        RWRETURN(None)
                elif 0x00ff0000 == header.ddspf.dwRBitMask:
                    d3dFormat = D3DFMT_X8R8G8B8

                    if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_X8R8G8B8):
                        rasFormat = rwRASTERFORMAT888
                    else:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                        RWRETURN(None)
                elif 0x0000f800 == header.ddspf.dwRBitMask:
                    d3dFormat = D3DFMT_R5G6B5

                    if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_R5G6B5):
                        rasFormat = rwRASTERFORMAT565
                    else:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                        RWRETURN(None)
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                    RWRETURN(None)

                if not convert:
                    RwUInt32 width, height

                    RWASSERT(rwRASTERFORMATDEFAULT != rasFormat)

                    # Check size
                    width = header.dwWidth
                    height = header.dwHeight

                    _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | rasFormat | mipMapped)

                    if header.dwWidth != width or header.dwHeight != height:
                        RWRETURN(None)
                    else:
                        raster = RwRasterCreate(header.dwWidth, header.dwHeight, 0, rwRASTERTYPETEXTURE | rwRASTERDONTALLOCATE | rasFormat | mipMapped)

                        if None == raster:
                            RWRETURN(None)
                        else:
                            levels: "RwUInt32" = None

                            rasExt = RASTEREXTFROMRASTER(raster)

                            rasExt.cube = True

                            if _RwD3D9DeviceCaps.CubeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT | D3DPTFILTERCAPS_MIPFLINEAR):
                                levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )
                            else:
                                # #ifdef RWDEBUG
                                if header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP:
                                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture mip-mapping not supported")
                                # #endif

                                levels = 1

                            hr = DXCHECK( IDirect3DDevice9_CreateCubeTexture(_RwD3DDevice, raster.width, levels, 0, d3dFormat, D3DPOOL_MANAGED, (LPDIRECT3DCUBETEXTURE9 *) &(rasExt.texture), None))
                            if FAILED(hr):
                                RWRETURN(None)

                            # Remove the rwRASTERDONTALLOCATE flag so it will get destroyed
                            raster.cFlags &= ~rwRASTERDONTALLOCATE

                            rasExt.d3dFormat = d3dFormat

                            # #if defined(RWDEBUG)
                            NumTextureRasters += 1
                            # #endif /* defined(RWDEBUG) */
        else:
            if header.ddspf.dwRGBBitCount == 24:
                if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_R8G8B8):
                    d3dFormat = D3DFMT_R8G8B8
                else:
                    convert = True
            elif 0x00ff0000 == header.ddspf.dwRBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_X8R8G8B8):
                    d3dFormat = D3DFMT_X8R8G8B8
                else:
                    convert = True
            elif 0x0000f800 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_R5G6B5
            elif 0x000000e0 == header.ddspf.dwRBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_R3G3B2):
                    d3dFormat = D3DFMT_R3G3B2
                else:
                    convert = True
            else:
                RWRETURN(None)

            if not convert:
                RwUInt32 width, height

                RWASSERT(d3dFormat != 0)

                # Check size
                width = header.dwWidth
                height = header.dwHeight

                _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | mipMapped)

                if header.dwWidth != width or header.dwHeight != height:
                    convert = True
                else:
                    raster = RwD3D9RasterCreate(header.dwWidth, header.dwHeight, d3dFormat, rwRASTERTYPETEXTURE | mipMapped)

                    if None == raster:
                        RWRETURN(None)
    elif DDS_RGBA == header.ddspf.dwFlags:
        d3dFormat = 0

        #@{ Jaewon 20041108
        # 3d texture support
        if volumeTexture:
            rasFormat = rwRASTERFORMATDEFAULT

            if 0x00ff0000 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_A8R8G8B8

                if _rwD3D9CheckValidVolumeTextureFormat(D3DFMT_A8R8G8B8):
                    rasFormat = rwRASTERFORMAT8888
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                    RWRETURN(None)
            elif 0x00007c00 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_A1R5G5B5

                if _rwD3D9CheckValidVolumeTextureFormat(D3DFMT_A1R5G5B5):
                    rasFormat = rwRASTERFORMAT1555
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                    RWRETURN(None)
            elif 0x00000f00 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_A4R4G4B4

                if _rwD3D9CheckValidVolumeTextureFormat(D3DFMT_A4R4G4B4):
                    rasFormat = rwRASTERFORMAT4444
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                    RWRETURN(None)
            else:
                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
                RWRETURN(None)

            if not convert:
                RwUInt32 width, height

                RWASSERT(rwRASTERFORMATDEFAULT != rasFormat)

                # Check size
                width = header.dwWidth
                height = header.dwHeight

                _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | rasFormat | mipMapped)

                if header.dwWidth != width or header.dwHeight != height:
                    RWRETURN(None)
                else:
                    raster = RwRasterCreate(header.dwWidth, header.dwHeight, 0, rwRASTERTYPETEXTURE | rwRASTERDONTALLOCATE | rasFormat | mipMapped)

                    if None == raster:
                        RWRETURN(None)
                    else:
                        levels: "RwUInt32" = None

                        rasExt = RASTEREXTFROMRASTER(raster)

                        rasExt.cube = True+1

                        if _RwD3D9DeviceCaps.VolumeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT | D3DPTFILTERCAPS_MIPFLINEAR):
                            levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )
                        else:
                            # #ifdef RWDEBUG
                            if header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP:
                                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture mip-mapping not supported")
                            # #endif

                            levels = 1

                        hr = DXCHECK( IDirect3DDevice9_CreateVolumeTexture(_RwD3DDevice, header.dwWidth, header.dwHeight, header.dwDepth, levels, 0, d3dFormat, D3DPOOL_MANAGED, (LPDIRECT3DVOLUMETEXTURE9 *) &(rasExt.texture), None))
                        if FAILED(hr):
                            RWRETURN(None)

                        # Remove the rwRASTERDONTALLOCATE flag so it will get destroyed
                        raster.cFlags &= ~rwRASTERDONTALLOCATE

                        rasExt.d3dFormat = d3dFormat

                        # #if defined(RWDEBUG)
                        NumTextureRasters += 1
                        # #endif /* defined(RWDEBUG) */
        else:
            #@} Jaewon
            if cubeTexture:
                rasFormat = rwRASTERFORMATDEFAULT

                if 0x00ff0000 == header.ddspf.dwRBitMask:
                    d3dFormat = D3DFMT_A8R8G8B8

                    if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_A8R8G8B8):
                        rasFormat = rwRASTERFORMAT8888
                    else:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                        RWRETURN(None)
                elif 0x00007c00 == header.ddspf.dwRBitMask:
                    d3dFormat = D3DFMT_A1R5G5B5

                    if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_A1R5G5B5):
                        rasFormat = rwRASTERFORMAT1555
                    else:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                        RWRETURN(None)
                elif 0x00000f00 == header.ddspf.dwRBitMask:
                    d3dFormat = D3DFMT_A4R4G4B4

                    if _rwD3D9CheckValidCubeTextureFormat(D3DFMT_A4R4G4B4):
                        rasFormat = rwRASTERFORMAT4444
                    else:
                        RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                        RWRETURN(None)
                else:
                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                    RWRETURN(None)

                if not convert:
                    RwUInt32 width, height

                    RWASSERT(rwRASTERFORMATDEFAULT != rasFormat)

                    # Check size
                    width = header.dwWidth
                    height = header.dwHeight

                    _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | rasFormat | mipMapped)

                    if header.dwWidth != width or header.dwHeight != height:
                        RWRETURN(None)
                    else:
                        raster = RwRasterCreate(header.dwWidth, header.dwHeight, 0, rwRASTERTYPETEXTURE | rwRASTERDONTALLOCATE | rasFormat | mipMapped)

                        if None == raster:
                            RWRETURN(None)
                        else:
                            levels: "RwUInt32" = None

                            rasExt = RASTEREXTFROMRASTER(raster)

                            rasExt.cube = True

                            if _RwD3D9DeviceCaps.CubeTextureFilterCaps & (D3DPTFILTERCAPS_MIPFPOINT | D3DPTFILTERCAPS_MIPFLINEAR):
                                levels = ( (header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP) ? header.dwMipMapCount : 1 )
                            else:
                                # #ifdef RWDEBUG
                                if header.dwHeaderFlags & DDS_HEADER_FLAGS_MIPMAP:
                                    RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture mip-mapping not supported")
                                # #endif

                                levels = 1

                            hr = DXCHECK( IDirect3DDevice9_CreateCubeTexture(_RwD3DDevice, raster.width, levels, 0, d3dFormat, D3DPOOL_MANAGED, (LPDIRECT3DCUBETEXTURE9 *) &(rasExt.texture), None))
                            if FAILED(hr):
                                RWRETURN(None)

                            # Remove the rwRASTERDONTALLOCATE flag so it will get destroyed
                            raster.cFlags &= ~rwRASTERDONTALLOCATE

                            rasExt.d3dFormat = d3dFormat

                            # #if defined(RWDEBUG)
                            NumTextureRasters += 1
                            # #endif /* defined(RWDEBUG) */
        else:
            if 0x00ff0000 == header.ddspf.dwRBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A8R8G8B8):
                    d3dFormat = D3DFMT_A8R8G8B8
                else:
                    convert = True
            elif 0x00007c00 == header.ddspf.dwRBitMask:
                d3dFormat = D3DFMT_A1R5G5B5
            elif 0x00000f00 == header.ddspf.dwRBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                    d3dFormat = D3DFMT_A4R4G4B4
                else:
                    convert = True
            elif 0x000003ff == header.ddspf.dwRBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A2R10G10B10):
                    d3dFormat = D3DFMT_A2R10G10B10
                else:
                    convert = True
            elif 0x000003ff == header.ddspf.dwBBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A2B10G10R10):
                    d3dFormat = D3DFMT_A2B10G10R10
                else:
                    convert = True
            elif 0x000000e0 == header.ddspf.dwRBitMask:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A8R3G3B2):
                    d3dFormat = D3DFMT_A8R3G3B2
                else:
                    convert = True
            else:
                RWRETURN(None)

            if not convert:
                RwUInt32 width, height

                RWASSERT(d3dFormat != 0)

                # Check size
                width = header.dwWidth
                height = header.dwHeight

                _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | mipMapped)

                if header.dwWidth != width or header.dwHeight != height:
                    convert = True
                else:
                    raster = RwD3D9RasterCreate(header.dwWidth, header.dwHeight, d3dFormat, rwRASTERTYPETEXTURE | mipMapped)

                    if None == raster:
                        RWRETURN(None)
    else:
        # Luminance and palette formats
        d3dFormat = 0

        #@{ Jaewon 20041108
        # 3d texture support
        if volumeTexture:
            RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Volume texture format not supported")
            RWRETURN(None)
        else:
            #@} Jaewon
            if cubeTexture:
                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Cube texture format not supported")
                RWRETURN(None)
        else:
            if header.ddspf.dwRGBBitCount == 16:
                if 0x0000ffff == header.ddspf.dwRBitMask:
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_L16):
                        d3dFormat = D3DFMT_L16
                    else:
                        convert = True
                elif 0x000000ff == header.ddspf.dwRBitMask and 0x0000ff00 == header.ddspf.dwABitMask:
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_A8L8):
                        d3dFormat = D3DFMT_A8L8
                    else:
                        convert = True
                else:
                    RWRETURN(None)
            elif header.ddspf.dwRGBBitCount == 8:
                if 0x000000ff == header.ddspf.dwRBitMask:
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_L8):
                        d3dFormat = D3DFMT_L8
                    else:
                        convert = True
                elif 0x000000ff == header.ddspf.dwABitMask:
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_A8):
                        d3dFormat = D3DFMT_A8
                    else:
                        convert = True
                elif 0x0000000f == header.ddspf.dwRBitMask and 0x000000f0 == header.ddspf.dwABitMask:
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_A4L4):
                        d3dFormat = D3DFMT_A4L4
                    else:
                        convert = True
                elif 0 == header.ddspf.dwRBitMask and 0 == header.ddspf.dwGBitMask and 0 == header.ddspf.dwBBitMask and 0 == header.ddspf.dwABitMask:
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_P8):
                        d3dFormat = D3DFMT_P8
                    else:
                        convert = True
                else:
                    RWRETURN(None)
            else:
                RWRETURN(None)

            if not convert:
                RwUInt32 width, height

                RWASSERT(d3dFormat != 0)

                # Check size
                width = header.dwWidth
                height = header.dwHeight

                _rwD3D9CheckRasterSize((RwInt32 *)&width, (RwInt32 *)&height, rwRASTERTYPETEXTURE | mipMapped)

                if header.dwWidth != width or header.dwHeight != height:
                    convert = True
                else:
                    raster = RwD3D9RasterCreate(header.dwWidth, header.dwHeight, d3dFormat, rwRASTERTYPETEXTURE | mipMapped)

                    if None == raster:
                        RWRETURN(None)
                    else:
                        if d3dFormat == D3DFMT_P8:
                            palette: "PALETTEENTRY" = None

                            palette = RwRasterLockPalette(raster, rwRASTERLOCKWRITE)
                            if palette != None:
                                if RwStreamRead(stream, palette, 256 * len(PALETTEENTRY)) != 256 * len(PALETTEENTRY):
                                    RwRasterUnlockPalette(raster)

                                    RwRasterDestroy(raster)

                                    RWRETURN(None)

                                RwRasterUnlockPalette(raster)

    if not convert:
        rasterNumMipLevels: "RwInt32" = None

        rasExt = RASTEREXTFROMRASTER(raster)

        # Load the surfaces
        rasterNumMipLevels = RwRasterGetNumLevels(raster)

        if mipMapped:
            numMipLevels = header.dwMipMapCount
        else:
            numMipLevels = 1

        RWASSERT( numMipLevels == rasterNumMipLevels)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if cubeTexture:
                if header.dwCubemapFlags & DDS_CUBEMAP_POSITIVEX:
                    rasExt.face = D3DCUBEMAP_FACE_POSITIVE_X

                    header.dwCubemapFlags &= ~DDS_CUBEMAP_POSITIVEX
                elif header.dwCubemapFlags & DDS_CUBEMAP_NEGATIVEX:
                    rasExt.face = D3DCUBEMAP_FACE_NEGATIVE_X

                    header.dwCubemapFlags &= ~DDS_CUBEMAP_NEGATIVEX
                elif header.dwCubemapFlags & DDS_CUBEMAP_POSITIVEY:
                    rasExt.face = D3DCUBEMAP_FACE_POSITIVE_Y

                    header.dwCubemapFlags &= ~DDS_CUBEMAP_POSITIVEY
                elif header.dwCubemapFlags & DDS_CUBEMAP_NEGATIVEY:
                    rasExt.face = D3DCUBEMAP_FACE_NEGATIVE_Y

                    header.dwCubemapFlags &= ~DDS_CUBEMAP_NEGATIVEY
                elif header.dwCubemapFlags & DDS_CUBEMAP_POSITIVEZ:
                    rasExt.face = D3DCUBEMAP_FACE_POSITIVE_Z

                    header.dwCubemapFlags &= ~DDS_CUBEMAP_POSITIVEZ
                elif header.dwCubemapFlags & DDS_CUBEMAP_NEGATIVEZ:
                    rasExt.face = D3DCUBEMAP_FACE_NEGATIVE_Z

                    header.dwCubemapFlags = 0
                else:
                    break

            for i in range(0, numMipLevels):
                if i >= rasterNumMipLevels:
                    # Skip mip level
                    size = D3D9RasterGetSize(raster, i)

                    RwStreamSkip(stream, size)
                else:
                    surfaceDesc: "D3DSURFACE_DESC" = None
                    pixels: "RwUInt8" = None

                    pixels = RwRasterLock(raster, i, rwRASTERLOCKWRITE)
                    RWASSERT(None != pixels)

                    #@{ Jaewon 20041108
                    # 3d texture support
                    if volumeTexture:
                        volumeDesc: "D3DVOLUME_DESC" = None
                        # Get the volume descriptor to find the size
                        IDirect3DVolumeTexture9_GetLevelDesc((rasExt.texture), i, volumeDesc)

                        # Load the volume
                        if DDS_FOURCC == header.ddspf.dwFlags:
                            RWRETURN(None)
                        else:
                            size = volumeDesc.Depth * (raster.stride)

                            if RwStreamRead(stream, pixels, size) != size:
                                RWRETURN(None)
                    else:
                        # Get the surface descriptor to find the size
                        IDirect3DTexture9_GetLevelDesc(rasExt.texture, i, surfaceDesc)

                        # Load the surface
                        if DDS_FOURCC == header.ddspf.dwFlags:
                            if D3DFMT_DXT1 == header.ddspf.dwFourCC or D3DFMT_DXT2 == header.ddspf.dwFourCC or D3DFMT_DXT3 == header.ddspf.dwFourCC or D3DFMT_DXT4 == header.ddspf.dwFourCC or D3DFMT_DXT5 == header.ddspf.dwFourCC:
                                if surfaceDesc.Height < 4:
                                    size = (rasExt.lockedRect.Pitch)
                                else:
                                    size = (surfaceDesc.Height / 4) * (rasExt.lockedRect.Pitch)
                            else:
                                size = surfaceDesc.Height * (rasExt.lockedRect.Pitch)

                            if RwStreamRead(stream, pixels, size) != size:
                                RWRETURN(None)
                        else:
                            size = surfaceDesc.Height * (rasExt.lockedRect.Pitch)

                            if RwStreamRead(stream, pixels, size) != size:
                                RWRETURN(None)
                    #@} Jaewon

                    RwRasterUnlock(raster)
        while cubeTexture and header.dwCubemapFlags:

            # Does this raster format have an alpha component
            if DDS_FOURCC == header.ddspf.dwFlags:
                pixelFormat: "RwRasterFormat" = None

                pixelFormat = (RwRasterFormat)
                (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK)

                if D3DFMT_DXT1 == rasExt.d3dFormat:
                    rasExt.alpha = D3D9RasterDXT1HasAlpha(raster)

                    if rasExt.alpha == False:
                        raster.cFormat &= ~(rwRASTERFORMATPIXELFORMATMASK >> 8)
                        raster.cFormat |= (rwRASTERFORMAT565 >> 8)
                    else:
                        raster.cFormat &= ~(rwRASTERFORMATPIXELFORMATMASK >> 8)
                        raster.cFormat |= (rwRASTERFORMAT1555 >> 8)
                        raster.depth = 16
                elif D3DFMT_DXT2 == rasExt.d3dFormat or D3DFMT_DXT3 == rasExt.d3dFormat or D3DFMT_DXT4 == rasExt.d3dFormat or D3DFMT_DXT5 == rasExt.d3dFormat:

                    rasExt.alpha = True

                    raster.cFormat &= ~(rwRASTERFORMATPIXELFORMATMASK >> 8)
                    raster.cFormat |= (rwRASTERFORMAT4444 >> 8)
                    raster.depth = 16
                else:
                    rasExt.alpha = _rwD3D9PixelFormatInfo[rasExt.d3dFormat].alpha
                    raster.depth = _rwD3D9PixelFormatInfo[rasExt.d3dFormat].depth
                    raster.cFormat &= ~(rwRASTERFORMATPIXELFORMATMASK >> 8)
                    raster.cFormat |= (_rwD3D9PixelFormatInfo[rasExt.d3dFormat].rwFormat >> 8)
        elif (header.ddspf.dwFlags & DDS_ALPHAPIXELS) != 0 or header.ddspf.dwABitMask != 0:
            rasExt.alpha = True
        else:
            rasExt.alpha = False
    else:
        pixels = None
        palette = None
        image: "RwImage" = None
        rasFormat = 0
        pitch: "RwUInt32" = None

        #
        # Read to a 32 bits image and later create a raster from it

        # Load the first mipmap level
        if DDS_FOURCC == header.ddspf.dwFlags:
            RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Compressed texture format not supported, converting to a default texture format.")

            if header.dwPitchOrLinearSize == 0:
                if header.ddspf.dwFourCC < D3DFMT_DXT1 or header.ddspf.dwFourCC > D3DFMT_DXT5:
                    pitch = header.dwWidth *
                    (_rwD3D9PixelFormatInfo[header.ddspf.dwFourCC].depth >> 3)

                    size = header.dwHeight * pitch
                else:
                    RwUInt32 shift, blocksX, blocksY, totalBlocks

                    if D3DFMT_DXT1 == header.ddspf.dwFourCC:
                        shift = 3
                        /* 64Bits / 8 = 8. 2^3 = 8 */
                    elif D3DFMT_DXT2 == header.ddspf.dwFourCC or D3DFMT_DXT3 == header.ddspf.dwFourCC or D3DFMT_DXT4 == header.ddspf.dwFourCC or D3DFMT_DXT5 == header.ddspf.dwFourCC:
                        shift = 4
                        /* 128Bits / 8 = 16. 2^4 = 16 */

                    blocksX = header.dwWidth >> 2
                    if blocksX == 0:
                        blocksX = 1

                    blocksY = header.dwHeight >> 2
                    if blocksY == 0:
                        blocksY = 1

                    totalBlocks = blocksX * blocksY

                    size = totalBlocks << shift
            else:
                size = header.dwPitchOrLinearSize
        else:
            RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D9RasterStreamReadDDS", "Texture format or dimensions not supported, converting to a default texture.")

            if header.dwHeaderFlags & DDS_HEADER_FLAGS_LINEARSIZE:
                size = header.dwPitchOrLinearSize

                if header.ddspf.dwRGBBitCount == 8:
                    pitch = header.dwWidth
                elif header.ddspf.dwRGBBitCount == 16:
                    pitch = header.dwWidth * 2
                elif header.ddspf.dwRGBBitCount == 24:
                    pitch = header.dwWidth * 3
                elif header.ddspf.dwRGBBitCount == 32:
                    pitch = header.dwWidth * 4
                elif header.ddspf.dwRGBBitCount == 64:
                    pitch = header.dwWidth * 8
                elif 0x00ff0000 == header.ddspf.dwRBitMask:
                    pitch = header.dwWidth * 4
                else:
                    pitch = header.dwWidth * 2
            else:
                if header.dwPitchOrLinearSize == 0:
                    if header.ddspf.dwRGBBitCount == 8:
                        header.dwPitchOrLinearSize = header.dwWidth
                    elif header.ddspf.dwRGBBitCount == 16:
                        header.dwPitchOrLinearSize = header.dwWidth * 2
                    elif header.ddspf.dwRGBBitCount == 24:
                        header.dwPitchOrLinearSize = header.dwWidth * 3
                    elif header.ddspf.dwRGBBitCount == 32:
                        header.dwPitchOrLinearSize = header.dwWidth * 4
                    elif header.ddspf.dwRGBBitCount == 64:
                        header.dwPitchOrLinearSize = header.dwWidth * 8
                    elif 0x00ff0000 == header.ddspf.dwRBitMask:
                        header.dwPitchOrLinearSize = header.dwWidth * 4
                    else:
                        header.dwPitchOrLinearSize = header.dwWidth * 2

                size = header.dwPitchOrLinearSize * header.dwHeight

                pitch = header.dwPitchOrLinearSize

        # Palette?
        if header.ddspf.dwRGBBitCount == 8 and 0 == header.ddspf.dwRBitMask and 0 == header.ddspf.dwGBitMask and 0 == header.ddspf.dwBBitMask and 0 == header.ddspf.dwABitMask:
            # Read palette
            palette = RwMalloc(256 * len(RwRGBA), rwID_IMAGE | rwMEMHINTDUR_FUNCTION)

            if RwStreamRead(stream, palette, 256 * len(RwRGBA)) != 256 * len(RwRGBA):
                RwFree(palette)

                RWRETURN(None)

        # Read pixel data
        pixels = RwMalloc(size, rwID_IMAGE | rwMEMHINTDUR_FUNCTION)

        if RwStreamRead(stream, pixels, size) != size:
            RwFree(pixels)

            RWRETURN(None)

        # Create an image
        image = RwImageCreate(header.dwWidth, header.dwHeight, 32)

        if None == image:
            RwFree(pixels)

            RWRETURN(None)

        RwImageAllocatePixels(image)

        # Convert the dds to 32 bits
        if DDS_FOURCC == header.ddspf.dwFlags:
            match header.ddspf.dwFourCC:
                case D3DFMT_A16B16G16R16:
                    srcPixel: "RwUInt8" = None
                    dstPixel: "RwRGBA" = None
                    RwUInt32 j, i

                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            dstPixel.red = srcPixel[0 * 2 + 1]
                            dstPixel.green = srcPixel[1 * 2 + 1]
                            dstPixel.blue = srcPixel[2 * 2 + 1]
                            dstPixel.alpha = srcPixel[3 * 2 + 1]

                            srcPixel += 8
                            dstPixel += 1
                break

                case D3DFMT_DXT1:
                    if _rwD3D9DecompressDXT1(header.dwWidth, header.dwHeight, image.cpPixels, pixels):
                        rasFormat = rwRASTERFORMAT1555
                else:
                    rasFormat = rwRASTERFORMAT565
                break

                case D3DFMT_DXT2:
                    case D3DFMT_DXT3:
                        if _rwD3D9CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                            rasFormat = rwRASTERFORMAT4444
                else:
                    rasFormat = rwRASTERFORMAT1555

                _rwD3D9DecompressDXT3(header.dwWidth, header.dwHeight, image.cpPixels, pixels)
                break

                case D3DFMT_DXT4:
                    case D3DFMT_DXT5:
                        if _rwD3D9CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                            rasFormat = rwRASTERFORMAT4444
                else:
                    rasFormat = rwRASTERFORMAT1555

                _rwD3D9DecompressDXT5(header.dwWidth, header.dwHeight, image.cpPixels, pixels)
                break
        elif DDS_RGB == header.ddspf.dwFlags:
            dstPixel: "RwRGBA" = None
            RwUInt32 j, i

            if header.ddspf.dwRGBBitCount == 24:
                srcPixel: "RwUInt8" = None

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        dstPixel.red = srcPixel[2]
                        dstPixel.green = srcPixel[1]
                        dstPixel.blue = srcPixel[0]
                        dstPixel.alpha = 0xFF

                        srcPixel += 3
                        dstPixel += 1
            elif 0x00ff0000 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt32" = None

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        srcPixel += 1

                        dstPixel.alpha = 0xFF
                        dstPixel.red = ((pixIn >> 16) & 0xFF)
                        dstPixel.green = ((pixIn >> 8) & 0xFF)
                        dstPixel.blue = ((pixIn) & 0xFF)

                        dstPixel += 1
            elif 0x0000f800 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt16" = None

                rasFormat = rwRASTERFORMAT565

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        dstPixel.alpha = 0xFF
                        dstPixel.red = ((pixIn >> 8) & 0xF8)
                        dstPixel.green = ((pixIn >> 3) & 0xFC)
                        dstPixel.blue = ((pixIn << 3) & 0xF8)

                        srcPixel += 1
                        dstPixel += 1
            elif 0x000000e0 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt8" = None

                rasFormat = rwRASTERFORMAT565

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        dstPixel.red = ((pixIn >> 0) & 0xE0)
                        dstPixel.green = ((pixIn << 3) & 0xE0)
                        dstPixel.blue = ((pixIn << 6) & 0xC0)
                        dstPixel.alpha = 0xFF

                        srcPixel += 1
                        dstPixel += 1
        elif DDS_RGBA == header.ddspf.dwFlags:
            dstPixel: "RwRGBA" = None
            RwUInt32 j, i

            if 0x00ff0000 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt32" = None

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        srcPixel += 1

                        dstPixel.red = ((pixIn >> 16) & 0xFF)
                        dstPixel.green = ((pixIn >> 8) & 0xFF)
                        dstPixel.blue = ((pixIn) & 0xFF)
                        dstPixel.alpha = (pixIn >> 24)

                        dstPixel += 1
            elif 0x00007c00 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt16" = None

                rasFormat = rwRASTERFORMAT1555

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        if (pixIn >> 8) & 0x80:
                            dstPixel.alpha = 0xFF
                        else:
                            dstPixel.alpha = 0x00

                        dstPixel.red = ((pixIn >> 7) & 0xF8)
                        dstPixel.green = ((pixIn >> 2) & 0xF8)
                        dstPixel.blue = ((pixIn << 3) & 0xF8)

                        srcPixel += 1
                        dstPixel += 1
            elif 0x00000f00 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt16" = None

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        dstPixel.alpha = ((pixIn >> 8) & 0xF0)
                        dstPixel.red = ((pixIn >> 4) & 0xF0)
                        dstPixel.green = ((pixIn >> 0) & 0xF0)
                        dstPixel.blue = ((pixIn << 4) & 0xF0)

                        srcPixel += 1
                        dstPixel += 1
            elif 0x000003ff == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt32" = None

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        srcPixel += 1

                        dstPixel.red = ((pixIn >> 22) & 0xFF)
                        dstPixel.green = ((pixIn >> 12) & 0xFF)
                        dstPixel.blue = ((pixIn >> 2) & 0xFF)
                        dstPixel.alpha = ((pixIn >> 30) * (0xff / 0x03))

                        dstPixel += 1
            elif 0x000000e0 == header.ddspf.dwRBitMask:
                srcPixel: "RwUInt16" = None

                rasFormat = rwRASTERFORMAT4444

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        dstPixel.red = ((pixIn >> 0) & 0xE0)
                        dstPixel.green = ((pixIn << 3) & 0xE0)
                        dstPixel.blue = ((pixIn << 6) & 0xC0)
                        dstPixel.alpha = (pixIn >> 8)

                        srcPixel += 1
                        dstPixel += 1
            elif 0x000003ff == header.ddspf.dwBBitMask:
                srcPixel: "RwUInt32" = None

                for j in range(0, header.dwHeight):
                    srcPixel = (pixels + (pitch * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    for i in range(0, header.dwWidth):
                        pixIn = *srcPixel

                        srcPixel += 1

                        dstPixel.red = ((pixIn >> 2) & 0xFF)
                        dstPixel.green = ((pixIn >> 12) & 0xFF)
                        dstPixel.blue = ((pixIn >> 22) & 0xFF)
                        dstPixel.alpha = ((pixIn >> 30) * (0xff / 0x03))

                        dstPixel += 1
        else:
            dstPixel: "RwRGBA" = None
            RwUInt32 j, i

            # Luminance and palette formats
            if header.ddspf.dwRGBBitCount == 16:
                srcPixel: "RwUInt16" = None

                if 0x0000ffff == header.ddspf.dwRBitMask:
                    /* D3DFMT_L16 */
                    if _rwD3D9CheckValidTextureFormat(D3DFMT_L8):
                        rasFormat = rwRASTERFORMATLUM8

                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            pixIn = ((*srcPixel) >> 8)

                            srcPixel += 1

                            dstPixel.red = pixIn
                            dstPixel.green = pixIn
                            dstPixel.blue = pixIn
                            dstPixel.alpha = 0xff

                            dstPixel += 1
                elif 0x000000ff == header.ddspf.dwRBitMask and 0x0000ff00 == header.ddspf.dwABitMask:
                    /* D3DFMT_A8L8 */
                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            pixIn = *srcPixel

                            srcPixel += 1

                            dstPixel.red = (pixIn & 0xff)
                            dstPixel.green = (pixIn & 0xff)
                            dstPixel.blue = (pixIn & 0xff)
                            dstPixel.alpha = (pixIn >> 8)

                            dstPixel += 1
            elif header.ddspf.dwRGBBitCount == 8:
                srcPixel: "RwUInt8" = None

                if 0x000000ff == header.ddspf.dwRBitMask:
                    /* D3DFMT_L8 */
                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            pixIn = *srcPixel

                            srcPixel += 1

                            dstPixel.red = pixIn
                            dstPixel.green = pixIn
                            dstPixel.blue = pixIn
                            dstPixel.alpha = 0xff

                            dstPixel += 1
                elif 0x000000ff == header.ddspf.dwABitMask:
                    /* D3DFMT_A8 */
                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            pixIn = *srcPixel

                            srcPixel += 1

                            dstPixel.red = 0xff
                            dstPixel.green = 0xff
                            dstPixel.blue = 0xff
                            dstPixel.alpha = pixIn

                            dstPixel += 1
                elif 0x0000000f == header.ddspf.dwRBitMask and 0x000000f0 == header.ddspf.dwABitMask:
                    /* D3DFMT_A4L4 */
                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            pixIn = *srcPixel

                            srcPixel += 1

                            dstPixel.red = (pixIn << 4)
                            dstPixel.green = (pixIn << 4)
                            dstPixel.blue = (pixIn << 4)
                            dstPixel.alpha = (pixIn & 0xf0)

                            dstPixel += 1
                elif 0 == header.ddspf.dwRBitMask and 0 == header.ddspf.dwGBitMask and 0 == header.ddspf.dwBBitMask and 0 == header.ddspf.dwABitMask:
                    RWASSERT(palette != None)

                    for j in range(0, header.dwHeight):
                        srcPixel = (pixels + (pitch * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        for i in range(0, header.dwWidth):
                            pixIn = *srcPixel

                            srcPixel += 1

                            dstPixel.red = palette[pixIn].red
                            dstPixel.green = palette[pixIn].green
                            dstPixel.blue = palette[pixIn].blue
                            dstPixel.alpha = palette[pixIn].alpha

                            dstPixel += 1

        RwFree(pixels)

        if palette != None:
            RwFree(palette)

        if rasFormat == 0:
            rasFormat = _rwD3D9ImageFindFormat(image)

            rasFormat = _rwD3D9FindCorrectRasterFormat(rwRASTERTYPETEXTURE, rasFormat)

        if mipMapped:
            mipMapped |= rwRASTERFORMATAUTOMIPMAP

        # Create a raster
        raster = RwRasterCreate(header.dwWidth, header.dwHeight, 0, rwRASTERTYPETEXTURE | rasFormat | mipMapped)

        if None == raster:
            RwImageDestroy(image)

            RWRETURN(None)

        # Check dimensions
        if RwImageGetWidth(image) != RwRasterGetWidth(raster) or RwImageGetHeight(image) != RwRasterGetHeight(raster):
            resampledimage: "RwImage" = None

            resampledimage = RwImageCreateResample(image, RwRasterGetWidth(raster), RwRasterGetHeight(raster))

            RwImageDestroy(image)

            image = resampledimage

        # Convert image to raster
        RwRasterSetFromImage(raster, image)

        RwImageDestroy(image)

    RWRETURN(raster)

#
# rwD3D9DXTTextureRead
#
# On entry   :
# On exit    :
static RwTexture *
rwD3D9DXTTextureRead(const RwChar *name, const RwChar *fullPathName)
    stream: "RwStream" = None
    raster: "RwRaster" = None
    texture: "RwTexture" = None

    RWFUNCTION(RWSTRING("rwD3D9DXTTextureRead"))

    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, fullPathName)
    if not stream:
        RWRETURN(None)

    # Create raster from stream
    raster = RwD3D9RasterStreamReadDDS(stream)

    # Close the stream
    RwStreamClose(stream, None)

    # Check raster
    if raster == None:
        RWRETURN(None)

    # Create the texture
    texture = RwTextureCreate(raster)
    if not texture:
        RWASSERT(None != texture)
        RWRETURN(None)

    if RwRasterGetFormat(raster) & rwRASTERFORMATMIPMAP:
        RwTextureSetFilterMode(texture, rwFILTERLINEARMIPLINEAR)
    else:
        RwTextureSetFilterMode(texture, rwFILTERLINEAR)

    # Set the textures name
    RwTextureSetName(texture, name)

    RWRETURN(texture)

#
# \ingroup rwtextured3d9
# \ref RwD3D9DDSTextureRead creates an \ref RwTexture from a DDS file.
# This function currently supports all different flavors of DDS files,
# including DXT compressed textures, cube textures and mipmaps. The
# function will append a .dds extension to the filename. For example,
# the following line of code will search for test.dds.dds:
# \verbatim
# // This will fail!
# RwD3D9DDSTextureRead( "test.dds", NULL );
# \endverbatim
#
# If you try to load a raster with a format not supported by the video
# card drivers, RenderWare for Direct3D9 will automatically convert the
# texture to the most suitable raster format. However, there is no conversion of
# cubemap textures.
#
# For more information on DDS files, DXT compressed textures and cube textures,
# see the Direct3D9 SDK documentation.
#
# \param name     Name of the DDS file to be opened. Can be an absolute path
# or just a file name. In this case, the function will search
# for the file in the search path.
# \param maskname Currently unused
#
# \return The \ref RwTexture on success or a NULL pointer on error.
#
# \see RwD3D9RasterStreamReadDDS
# \see RwTextureRead
RwTexture *
def RwD3D9DDSTextureRead(name, __RWUNUSED__):
    fullPathName = [None] * 256  # was RwChar[256]
    pathElement: "RwChar" = None

    RWAPIFUNCTION(RWSTRING("RwD3D9DDSTextureRead"))
    RWASSERT(None != name)

    pathElement = RwImageGetPath()

    #
    # If we have an absolute path, ignore the search directory.
    # If we have no search path, use the current directory.
    # Either way, just copy the name.
    if (_rwpathisabsolute(name) == True) or (pathElement == None) or (pathElement[0] == '\0'):
        curChar: "RwChar" = None

        curChar = name + rwstrlen(name)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            curChar -= 1
        while curChar >= name and '\\' != *curChar:

            rwstrcpy(fullPathName, name)
        rwstrcat(fullPathName, ".dds")

        # Try to load the texture
        if RwFexist(fullPathName) != False:
            RWRETURN(rwD3D9DXTTextureRead(curChar + 1, fullPathName))
    else:
        # While we have a search path to try
        while pathElement and pathElement[0] != '\0':
            nextPathElement = rwstrchr(pathElement, rwSEARCHPATH_SEPARATOR)
            pathElementLength: "RwInt32" = None

            nextPathElement = rwstrchr(pathElement, rwSEARCHPATH_SEPARATOR)
            if nextPathElement:
                # Length of pathstring (in bytes)
                pathElementLength = nextPathElement - pathElement
                nextPathElement += 1
                /* Skip the separator */
            else:
                pathElementLength = rwstrlen(pathElement) * len(RwChar)

            # Full path + full name
            memcpy(fullPathName, pathElement, pathElementLength)
            rwstrcpy(((fullPathName) + pathElementLength), name)
            rwstrcat(fullPathName, ".dds")

            # Try to load the texture
            if RwFexist(fullPathName) != False:
                RWRETURN(rwD3D9DXTTextureRead(name, fullPathName))

            # On to the next path
            pathElement = nextPathElement

    RWERROR((E_RW_READTEXMASK, name, RWSTRING("(null)")))
    RWRETURN(None)

#
# \ingroup rwrasterd3d9
# \ref RwD3D9RasterIsCompressed is used to check if a raster is compressed or not.
#
# \param raster   Const pointer to the raster that is to be checked.
#
# \return Returns TRUE if the raster is compressed, FALSE otherwise.
#
# \see RwD3D9DDSTextureRead
RwBool
def RwD3D9RasterIsCompressed(raster):
    rasExt: "_rwD3D9RasterExt" = None

    RWAPIFUNCTION(RWSTRING("RwD3D9RasterIsCompressed"))
    RWASSERT(None != raster)

    rasExt = RASTEREXTFROMCONSTRASTER(raster)

    RWRETURN(rasExt.compressed != 0)
