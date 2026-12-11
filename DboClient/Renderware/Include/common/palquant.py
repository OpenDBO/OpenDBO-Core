# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/common/palquant.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/common/palquant.c` (1442 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import math  # surely this is on PyPI
from batypes import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)
from baresour import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from palquant import *  # noqa: F403 (it is fine)

#
# \ingroup rwpalquant
# \page rwpalquantoverview RwPalQuant Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# The API functions in this module can be used to convert a set of
# input images to a set of palettized images (usually 4 or 8 bit)
# that share a single palette. The input images might correspond,
# for example, to a set of mipmap levels.
#
# This functionality is used internally in certain image to
# raster conversion processes (e.g. \ref RwTextureRasterGenerateMipmaps).
#
# The quantization process involves initializing an \ref RwPalQuant
# object, accumulating pixel data for a series of images, resolving a
# palette, then generating the new palettized image data.
#
# The following code shows an example of generating a 4-bit palettized
# image (\c destImage) from a given source image (\c sourceImage).
#
# \code
#
# RwImage    *destImage;
# RwPalQuant  pq;
#
# destImage = RwImageCreate( RwImageGetWidth(sourceImage), RwImageGetHeight(sourceImage), 4);
# RwImageAllocatePixels(destImage);
#
# RwPalQuantInit(&pq);
# RwPalQuantAddImage(&pq, sourceImage, 1.0f);
# RwPalQuantResolvePalette(RwImageGetPalette(destImage), 16, &pq);
# RwPalQuantMatchImage(RwImageGetPixels(destImage), RwImageGetStride(destImage), RwImageGetDepth(destImage), FALSE, &pq, sourceImage);
# RwPalQuantTerm(&pq);
#
# \endcode
#
# The \ref RwPalQuant structure contains a color quantization tree. This
# has a maximum depth given by \ref RwPalQuantSetMaxDepth, which can be
# anything up to 8 (for 32-bit RGBA color depth). The highest values
# require significantly more memory and processing time. If this value is
# modified it should be done before calling \ref RwPalQuantInit. The
# current value may be queried using \ref RwPalQuantGetMaxDepth.
#

# #if defined (__MWERKS__)  (preprocessor? i barely know her)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline off
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */

RED = 0
GREEN = 1
BLUE = 2
ALPHA = 3

DEFAULTDEPTH = 6
QuantDepth = DEFAULTDEPTH


OctantMap = unsigned long

# local
splice = [None] * RWPALQUANT_MAXCOLOR  # was OctantMap[RWPALQUANT_MAXCOLOR]


# 
RwRGBARealLengthSq = lambda a: None
((a).red*(a).red + (a).green*(a).green \ + (a).blue*(a).blue + (a).alpha*(a).alpha)

# 
# 0.299 0.587 0.114 RGB ratios are normalized
void: "static" = None
def ToMatchSpace(col):
    RWFUNCTION(RWSTRING("ToMatchSpace"))
    RWASSERT(None != col)

    col.red *= 0.299 * (1/0.587)
    col.green *= 0.587 * (1/0.587)
    col.blue *= 0.114 * (1/0.587)
    col.alpha *= 0.587 * (1/0.587)

    RWRETURNVOID()

# 
void: "static" = None
def FromMatchSpace(ms):
    RWFUNCTION(RWSTRING("FromMatchSpace"))
    RWASSERT(None != ms)

    ms.red /= 0.299 * (1/0.587)
    ms.green /= 0.587 * (1/0.587)
    ms.blue /= 0.114 * (1/0.587)
    ms.alpha /= 0.587 * (1/0.587)

    RWRETURNVOID()

# 
static _rwPalQuantLeafNode *
def InitLeaf(Leaf):
    RWFUNCTION(RWSTRING("InitLeaf"))
    RWASSERT(Leaf)

    Leaf.palIndex = 0
    Leaf.weight = 0
    Leaf.ac.red = 0
    Leaf.ac.green = 0
    Leaf.ac.blue = 0
    Leaf.ac.alpha = 0
    Leaf.var = 0

    RWRETURN(Leaf)

# 
void: "static" = None
def LeafAddPixel(leaf, color, weight):
    rColor: "RwRGBAReal" = None
    offset: "RwRGBA" = None
    mask: "RwUInt8" = None

    RWFUNCTION(RWSTRING("LeafAddPixel"))
    RWASSERT(leaf)
    RWASSERT(color)

    # Calc color relative to origin of the quantization volume
    mask = ((1 << (RWPALQUANT_MAXDEPTH - QuantDepth)) - 1)

    offset.red = color.red & mask
    offset.green = color.green & mask
    offset.blue = color.blue & mask
    offset.alpha = color.alpha & mask

    RwRGBARealFromRwRGBA(rColor, offset)
    ToMatchSpace(rColor)

    # Accumulate weight, color offset squared, and color offset vector.
    # These will be converted to weighted variance and absolute color
    # during the palette resolve stage. We do it this way to minimise
    # precision problems.
    leaf.weight += weight
    leaf.var += weight * RwRGBARealLengthSq(rColor)
    RwRGBARealScale(rColor, rColor, weight)
    RwRGBARealAdd(leaf.ac, leaf.ac, rColor)

    RWRETURNVOID()


# 
void: "static" = None
def LeafCalcStats(leaf, origin):
    rColor: "RwRGBAReal" = None

    RWFUNCTION(RWSTRING("LeafCalcStats"))
    RWASSERT(leaf)
    RWASSERT(origin)

    # Datastructure should now have been filled with all pixel data
    # and we need to convert the leaf node values to the working
    # stats for resolving the palette.

    # Calculate weighted variance
    leaf.var -= RwRGBARealLengthSq(leaf.ac) / leaf.weight
    if leaf.var < 0.0:
        leaf.var = 0.0

    # Store ac as an absolute rather than an offset
    RwRGBARealFromRwRGBA(rColor, origin)
    ToMatchSpace(rColor)
    RwRGBARealScale(rColor, rColor, leaf.weight)
    RwRGBARealAdd(leaf.ac, leaf.ac, rColor)

    RWRETURNVOID()


# 
void: "static" = None
def StatsAdd(combined, set1, set2):
    # Combine stats for two sets. set1 == combined allowed.
    RWFUNCTION(RWSTRING("StatsAdd"))
    RWASSERT(combined)
    RWASSERT(set1)
    RWASSERT(set2)

    # First update variance which relies on weight and ac
    combined.var = set1.var + set2.var
    if set1.weight > 0 and set2.weight > 0:
        RwRGBAReal c1, c2
        RwReal recipWeight1, recipWeight2

        # Get difference of average colors of both sets
        recipWeight1 = 1 / set1.weight
        recipWeight2 = 1 / set2.weight
        RwRGBARealScale(c1, set1.ac, recipWeight1)
        RwRGBARealScale(c2, set2.ac, recipWeight2)
        RwRGBARealSub(c1, c1, c2)

        # Add weighted value squared to variance
        combined.var +=
        RwRGBARealLengthSq(c1) / (recipWeight1 + recipWeight2)

    # Now accumulate color vector and weight
    RwRGBARealAdd(combined.ac, set1.ac, set2.ac)
    combined.weight = set1.weight + set2.weight

    RWRETURNVOID()


# 
void: "static" = None
def StatsSub(remainder, whole, subset):
    # Subtract stats for subset from stats for whole. Effectively, this
    # does reverse of StatsAdd.

    RWFUNCTION(RWSTRING("StatsSub"))
    RWASSERT(remainder)
    RWASSERT(whole)
    RWASSERT(subset)
    RWASSERT(remainder != whole and remainder != subset)

    remainder.weight = whole.weight - subset.weight
    RwRGBARealSub(remainder.ac, whole.ac, subset.ac)

    remainder.var = whole.var - subset.var
    if remainder.weight > 0 and subset.weight > 0:
        RwRGBAReal c1, c2
        RwReal recipWeight1, recipWeight2

        # Get difference of average colors of both sets
        recipWeight1 = 1 / subset.weight
        recipWeight2 = 1 / remainder.weight
        RwRGBARealScale(c1, subset.ac, recipWeight1)
        RwRGBARealScale(c2, remainder.ac, recipWeight2)
        RwRGBARealSub(c1, c1, c2)

        # Subtract weighted value squared from variance
        remainder.var -=
        RwRGBARealLengthSq(c1) / (recipWeight1 + recipWeight2)

    RWRETURNVOID()

# 

#
# Note the use of 255.9999f value when generating the scale variable.
# This is used instead of 255.0f to prevent rounding errors.
void: "static" = None
def RepresentativeColor(rgb, node):
    rColor: "RwRGBAReal" = None
    rgba = [None] * 4  # was RwInt32[4]

    RWFUNCTION(RWSTRING("RepresentativeColor"))
    RWASSERT(node.weight > 0)

    RwRGBARealScale(rColor, node.ac, 1.0/node.weight)
    FromMatchSpace(rColor)

    rgba[0] = RwInt32FromRealMacro(rColor.red * 255.99)
    rgba[1] = RwInt32FromRealMacro(rColor.green * 255.99)
    rgba[2] = RwInt32FromRealMacro(rColor.blue * 255.99)
    rgba[3] = RwInt32FromRealMacro(rColor.alpha * 255.99)

    # clamp and assign
    rgb.red = 255
    if rgba[0] < 255:
        rgb.red = rgba[0]

    rgb.green = 255
    if rgba[1] < 255:
        rgb.green = rgba[1]

    rgb.blue = 255
    if rgba[2] < 255:
        rgb.blue = rgba[2]

    rgb.alpha = 255
    if rgba[3] < 255:
        rgb.alpha = rgba[3]

    RWRETURNVOID()

# 
static _rwPalQuantBranchNode *
def InitBranch(Branch):
    i: "int" = None

    RWFUNCTION(RWSTRING("InitBranch"))
    RWASSERT(Branch)

    for i in range(0, 16):
        Branch.dir[i] = None

    RWRETURN(Branch)

# 
OctantMap: "static" = None
def GetOctAdr(c):
    ColShift = RWPALQUANT_MAXDEPTH - QuantDepth

    RWFUNCTION(RWSTRING("GetOctAdr"))
    RWASSERT(c)

    RWRETURN((splice[c.red >> ColShift] << 3) | (splice[c.green >> ColShift] << 2) | (splice[c.blue >> ColShift] << 1) | (splice[c.alpha >> ColShift] << 0))

# 
static _rwPalQuantOctNode *
def AllocateToLeaf(pq, root, Octs, depth):

    RWFUNCTION(RWSTRING("AllocateToLeaf"))
    RWASSERT(pq)
    RWASSERT(root)

    # return leaf
    if depth == 0:
        RWRETURN(root)
    else:
        # populate branch
        if not root.Branch.dir[Octs & 15]:
            node: "_rwPalQuantOctNode" = None

            node = RwFreeListAlloc(pq.cubefreelist, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)
            root.Branch.dir[Octs & 15] = node
            InitBranch(node.Branch)
            if depth == 1:
                InitLeaf(node.Leaf)

        RWRETURN(AllocateToLeaf(pq, root.Branch.dir[Octs & 15], Octs >> 4, depth - 1))


#
# \ingroup rwpalquant
# \ref RwPalQuantSetMaxDepth sets the maximum depth of the tree used for
# palette quantization. The deeper the tree, the more memory and time will
# be used by the quantization process, but the better the results, particularly
# on images with subtle color gradients. This function should be used before
# initializing an \ref RwPalQuant object.
#
# \param depth     Maximum depth of tree to be used for quantization. Values
# should be less than or equal to 8.
#
# \see RwTextureRasterGenerateMipmaps
# \see RwPalQuantGetMaxDepth
void
def RwPalQuantSetMaxDepth(depth):
    RWAPIFUNCTION(RWSTRING("RwPalQuantSetMaxDepth"))

    RWASSERT((depth > 0) and (depth <= 8))

    QuantDepth = depth

    RWRETURNVOID()

#
# \ingroup rwpalquant
# \ref RwPalQuantGetMaxDepth returns the maximum depth of the tree used for
# palette quantization.
#
# \return Current maximum depth of tree used for quantization
#
# \see RwTextureRasterGenerateMipmaps
# \see RwPalQuantSetMaxDepth
#
RwUInt32
def RwPalQuantGetMaxDepth():
    RWAPIFUNCTION(RWSTRING("RwPalQuantGetMaxDepth"))

    RWRETURN(QuantDepth)

# 
#
# \ingroup rwpalquant
# \ref RwPalQuantAddImage adds each pixel in the image to the quantization
# tree population.
#
# \param pq        Palquant structure holding the quantization tree. This
# must have been initialized with \ref RwPalQuantInit.
# \param img       Image to add
# \param weight    Bias to use for these pixels.
#
# For a fixed weight value (e.g. '1'), the total weight of each image
# in a series of mipmap levels will naturally decrease due to each
# level having 4 times less pixels than the previous one. The \p weight
# value can be used to adjust the contribution of the higher levels.
#
# \see RwPalQuantInit
# \see RwPalQuantResolvePalette
# \see RwPalQuantMatchImage
void
def RwPalQuantAddImage(pq, img, weight):
    ColShift: "RwInt32" = None
    RwInt32 width, height, stride
    pixels: "RwUInt8" = None
    palette: "RwRGBA" = None

    RWAPIFUNCTION(RWSTRING("RwPalQuantAddImage"))
    RWASSERT(pq)
    RWASSERT(img)

    ColShift = RWPALQUANT_MAXDEPTH - QuantDepth

    # #if(defined(RWDEBUG))
    # Are developers generating palettes with a reduced tree
    # quantization depth? Is so, warn the developer that they
    # are not getting the best visual results.
    if QuantDepth < RWPALQUANT_MAXDEPTH:
        RWMESSAGE((RWSTRING("Palettising image with only %i bits of color precision. ") RWSTRING("Use RwPalQuantSetMaxDepth to improve color quality."),QuantDepth))
    else:
        RWMESSAGE((RWSTRING("Palettising image for maximum color quality.")))
    # #endif /* (defined(RWDEBUG)) */

    stride = RwImageGetStride(img)
    pixels = RwImageGetPixels(img)
    palette = RwImageGetPalette(img)
    height = RwImageGetHeight(img)

    match RwImageGetDepth(img):
        case (4):
            case (8):
                while height -= 1:
                    linePixels = pixels

                    width = RwImageGetWidth(img)
                    while width -= 1:
                        color = &palette[*linePixels]
                        leaf: "_rwPalQuantOctNode" = None
                        Octs: "OctantMap" = None

                        # build down to leaf
                        Octs = GetOctAdr(color)
                        leaf = AllocateToLeaf(pq, pq.root, Octs, QuantDepth)
                        LeafAddPixel(leaf.Leaf, color, weight)

                        linePixels += 1

                    pixels += stride
                break

        case (32):
            while height -= 1:
                color = pixels

                width = RwImageGetWidth(img)
                while width -= 1:
                    leaf: "_rwPalQuantOctNode" = None
                    Octs: "OctantMap" = None

                    # build down to leaf
                    Octs = GetOctAdr(color)
                    leaf = AllocateToLeaf(pq, pq.root, Octs, QuantDepth)
                    LeafAddPixel(leaf.Leaf, color, weight)

                    color += 1

                pixels += stride
            break

    RWRETURNVOID()

# 

# 
void: "static" = None
assignindex(_rwPalQuantOctNode *root, RwInt32 *origin, int depth, _rwPalQuantRGBABox *region, RwInt32 palIndex)
    testbox: "_rwPalQuantRGBABox" = None
    int i,dR,dG,dB,dA

    RWFUNCTION(RWSTRING("assignindex"))
    RWASSERT(origin)
    RWASSERT(region)

    if not root:
        RWRETURNVOID()

    testbox.col0[RED] = origin[RED]
    testbox.col0[GREEN] = origin[GREEN]
    testbox.col0[BLUE] = origin[BLUE]
    testbox.col0[ALPHA] = origin[ALPHA]
    testbox.col1[RED] = origin[RED] + (1 << depth)
    testbox.col1[GREEN] = origin[GREEN] + (1 << depth)
    testbox.col1[BLUE] = origin[BLUE] + (1 << depth)
    testbox.col1[ALPHA] = origin[ALPHA] + (1 << depth)

    # stop if testbox disjoint from region
    dR = testbox.col1[RED] - region.col0[RED]
    dG = testbox.col1[GREEN] - region.col0[GREEN]
    dB = testbox.col1[BLUE] - region.col0[BLUE]
    dA = testbox.col1[ALPHA] - region.col0[ALPHA]
    if dR <= 0 or dG <= 0 or dB <= 0 or dA <= 0:
        RWRETURNVOID()
    dR = testbox.col0[RED] - region.col1[RED]
    dG = testbox.col0[GREEN] - region.col1[GREEN]
    dB = testbox.col0[BLUE] - region.col1[BLUE]
    dA = testbox.col0[ALPHA] - region.col1[ALPHA]
    if dR >= 0 or dG >= 0 or dB >= 0 or dA >= 0:
        RWRETURNVOID()

    if depth == 0:
        root.Leaf.palIndex = palIndex
    else:
        depth -= 1
        for i in range(0, 16):
            suborigin = [None] * 4  # was RwInt32[4]

            suborigin[RED] = origin[RED] + (((i >> 3) & 1) << depth)
            suborigin[GREEN] = origin[GREEN] + (((i >> 2) & 1) << depth)
            suborigin[BLUE] = origin[BLUE] + (((i >> 1) & 1) << depth)
            suborigin[ALPHA] = origin[ALPHA] + (((i >> 0) & 1) << depth)

            assignindex(root.Branch.dir[i], suborigin, depth, region, palIndex)

    RWRETURNVOID()

# 

# Assign palIndex to leaves
void: "static" = None
def AssignPalIndex(root, cube, palIndex):
    origin = [None] * 4  # was RwInt32[4]

    RWFUNCTION(RWSTRING("AssignPalIndex"))
    RWASSERT(root)
    RWASSERT(cube)

    origin[RED] = 0
    origin[GREEN] = 0
    origin[BLUE] = 0
    origin[ALPHA] = 0
    assignindex(root, origin, QuantDepth, cube, palIndex)
    RWRETURNVOID()

# 
void: "static" = None
addvolume(_rwPalQuantOctNode *root, RwInt32 *origin, RwInt32 depth, _rwPalQuantRGBABox *region, _rwPalQuantLeafNode *volume)
    testbox: "_rwPalQuantRGBABox" = None
    RwInt32 i,dR,dG,dB,dA

    RWFUNCTION(RWSTRING("addvolume"))
    RWASSERT(origin)
    RWASSERT(region)

    if not root:
        RWRETURNVOID()

    testbox.col0[RED] = origin[RED]
    testbox.col0[GREEN] = origin[GREEN]
    testbox.col0[BLUE] = origin[BLUE]
    testbox.col0[ALPHA] = origin[ALPHA]
    testbox.col1[RED] = origin[RED] + (1 << depth)
    testbox.col1[GREEN] = origin[GREEN] + (1 << depth)
    testbox.col1[BLUE] = origin[BLUE]+ (1 << depth)
    testbox.col1[ALPHA] = origin[ALPHA] + (1 << depth)

    # stop if testbox disjoint from region
    dR = testbox.col1[RED] - region.col0[RED]
    dG = testbox.col1[GREEN] - region.col0[GREEN]
    dB = testbox.col1[BLUE] - region.col0[BLUE]
    dA = testbox.col1[ALPHA] - region.col0[ALPHA]
    if dR <= 0 or dG <= 0 or dB <= 0 or dA <= 0:
        RWRETURNVOID()
    dR = testbox.col0[RED] - region.col1[RED]
    dG = testbox.col0[GREEN] - region.col1[GREEN]
    dB = testbox.col0[BLUE] - region.col1[BLUE]
    dA = testbox.col0[ALPHA] - region.col1[ALPHA]
    if dR >= 0 or dG >= 0 or dB >= 0 or dA >= 0:
        RWRETURNVOID()

    # testbox wholly within region?
    dR = testbox.col0[RED] - region.col0[RED]
    dG = testbox.col0[GREEN] - region.col0[GREEN]
    dB = testbox.col0[BLUE] - region.col0[BLUE]
    dA = testbox.col0[ALPHA] - region.col0[ALPHA]
    if dR >= 0 and dG >= 0 and dB >= 0 and dA >= 0:
        dR = region.col1[RED] - testbox.col1[RED]
        dG = region.col1[GREEN] - testbox.col1[GREEN]
        dB = region.col1[BLUE] - testbox.col1[BLUE]
        dA = region.col1[ALPHA] - testbox.col1[ALPHA]
        if dR >= 0 and dG >= 0 and dB >= 0 and dA >= 0:
            StatsAdd(volume, volume, root.Leaf)
            RWRETURNVOID()

    if depth > 0:
        depth -= 1
        for i in range(0, 16):
            suborigin = [None] * 4  # was RwInt32[4]

            suborigin[RED] = origin[RED] + (((i >> 3) & 1) << depth)
            suborigin[GREEN] = origin[GREEN] + (((i >> 2) & 1) << depth)
            suborigin[BLUE] = origin[BLUE] + (((i >> 1) & 1) << depth)
            suborigin[ALPHA] = origin[ALPHA] + (((i >> 0) & 1) << depth)

            addvolume(root.Branch.dir[i], suborigin, depth, region, volume)

    RWRETURNVOID()

# 

# Compute accumulated statistics over a box
static _rwPalQuantLeafNode *
def BoxStats(Vol, root, cube):
    origin = [None] * 4  # was RwInt32[4]

    RWFUNCTION(RWSTRING("BoxStats"))
    RWASSERT(root)
    RWASSERT(cube)

    origin[RED] = 0
    origin[GREEN] = 0
    origin[BLUE] = 0
    origin[ALPHA] = 0
    InitLeaf(Vol)
    addvolume(root, origin, QuantDepth, cube, Vol)

    RWRETURN(Vol)

# 

# We want to minimize the sum of the variances of two subboxes.
RwReal: "static" = None
def FindBestCut(root, cube, chn, cuts, whole):
    leftcube: "_rwPalQuantRGBABox" = None
    _rwPalQuantLeafNode left, right
    RwReal minsum, sumvar
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("FindBestCut"))
    RWASSERT(root)
    RWASSERT(cube)
    RWASSERT(cuts)
    RWASSERT(whole)

    minsum = whole.var
    leftcube = *cube

    # #if 1

    # binary chop  - NB this appears to not converge on the same result.
    # (Strictly, the minimum of the variance sum does not necessarily
    # occur at the point where the two variances are equal, but it should
    # be pretty close)
    if True:  # scoped block (python does not have those, so here is an if)
        RwInt32 min,max

        min = cube.col0[chn]
        max = cube.col1[chn]
        while max - min > 1:
            i = min + ((max - min) >> 1)
            leftcube.col1[chn] = i

            BoxStats(left, root, leftcube)
            StatsSub(right, whole, left)

            if left.weight == 0:
                min = i
            else:
                if right.weight == 0:
                    max = i
            else:
                sumvar = left.var + right.var
                if sumvar < minsum:
                    minsum = sumvar
                    cuts[chn] = leftcube.col1[chn]

                if left.var < right.var:
                    min = i
                else:
                    max = i
    # #else
    if True:  # scoped block (python does not have those, so here is an if)
        lastsum: "RwReal" = None

        # exhaustive search
        lastsum = minsum
        for i in range(cube.col0[chn]+1, cube.col1[chn]):
            leftcube.col1[chn] = i

            BoxStats(left, root, leftcube)
            StatsSub(right, whole, left)

            if (left.weight > 0.0) and (right.weight > 0.0):
                sumvar = left.var + right.var

                if sumvar < minsum:
                    minsum = sumvar
                    cuts[chn] = i
                else:
                    if sumvar > lastsum:
                        # we've past the minimum
                        break

                lastsum = sumvar
    # #endif

    RWRETURN(minsum)

# 
RwBool: "static" = None
nCut(_rwPalQuantOctNode *root, _rwPalQuantLeafNode *whole, _rwPalQuantRGBABox *set1, _rwPalQuantRGBABox *set2)
    minvar = [None] * 4  # was RwReal[4]
    RwInt32 cuts[4],i,best

    RWFUNCTION(RWSTRING("nCut"))
    RWASSERT(whole.weight > 0)
    RWASSERT(set1)
    RWASSERT(set2)

    minvar[RED] = FindBestCut(root, set1, RED, cuts, whole)
    minvar[GREEN] = FindBestCut(root, set1, GREEN, cuts, whole)
    minvar[BLUE] = FindBestCut(root, set1, BLUE, cuts, whole)
    minvar[ALPHA] = FindBestCut(root, set1, ALPHA, cuts, whole)

    best = 0
    for i in range(0, 4):
        if minvar[i] < minvar[best]:
            best = i

    # did we find any splits?
    if minvar[best] < whole.var:
        *set2 = *set1
        set1.col1[best] = set2.col0[best] = cuts[best]

        RWRETURN(True)

    RWRETURN(False)

# 

static _rwPalQuantLeafNode *
def CalcNodeWeights(root, origin, depth):
    Leaf: "_rwPalQuantLeafNode" = None
    i: "int" = None

    RWFUNCTION(RWSTRING("CalcNodeWeights"))

    Leaf = None
    if root:
        Leaf = root.Leaf

        # is it a branch?
        if depth > 0:
            InitLeaf(Leaf)
            for i in range(0, 16):
                suborigin: "RwRGBA" = None
                SubNode: "_rwPalQuantLeafNode" = None
                shift = depth - 1 + (RWPALQUANT_MAXDEPTH - QuantDepth)

                suborigin.red = origin.red + (((i >> 3) & 1) << shift)
                suborigin.green = origin.green + (((i >> 2) & 1) << shift)
                suborigin.blue = origin.blue + (((i >> 1) & 1) << shift)
                suborigin.alpha = origin.alpha + (((i >> 0) & 1) << shift)

                SubNode = CalcNodeWeights(root.Branch.dir[i], suborigin, depth - 1)
                if SubNode:
                    StatsAdd(Leaf, Leaf, SubNode)
        else:
            # Generate stats for a leaf
            LeafCalcStats(Leaf, origin)

    RWRETURN(Leaf)

# 
int: "static" = None
def CountLeafs(root, depth):
    RwInt32 i, n

    RWFUNCTION(RWSTRING("CountLeafs"))

    n = 0
    if root:
        # is it a branch?
        if depth > 0:
            for i in range(0, 16):
                n += CountLeafs(root.Branch.dir[i], depth - 1)
        else:
            n = 1

    RWRETURN(n)

# 
int: "static" = None
def CountNodes(root, depth):
    RwInt32 i, n

    RWFUNCTION(RWSTRING("CountNodes"))

    n = 0
    if root:
        n = 1

        # is it a branch?
        if depth > 0:
            for i in range(0, 16):
                n += CountNodes(root.Branch.dir[i], depth - 1)

    RWRETURN(n)

# 
int: "static" = None
def ExtractNodes(root, palette, nodeIndex, depth):
    RWFUNCTION(RWSTRING("ExtractNodes"))

    if root:
        # is it a branch?
        if depth > 0:
            i: "RwInt32" = None

            for i in range(0, 16):
                nodeIndex = ExtractNodes(root.Branch.dir[i], palette, nodeIndex, depth - 1)
        else:
            RepresentativeColor(palette[nodeIndex], root.Leaf)

            root.Leaf.palIndex = nodeIndex
            nodeIndex += 1

    RWRETURN(nodeIndex)

# 
RwUInt8: "static" = None
def GetIndex(root, Octs, depth):
    result: "RwUInt8" = None

    RWFUNCTION(RWSTRING("GetIndex"))
    RWASSERT(root)

    if depth == 0:
        result = root.Leaf.palIndex
    else:
        result = GetIndex(root.Branch.dir[Octs & 15], Octs >> 4, depth - 1)

    RWRETURN(result)

# 
#
# \ingroup rwpalquant
# \ref RwPalQuantResolvePalette uses the quantization tree in an \ref
# RwPalQuant object to find a set of representative colors
# and store them in the specified palette.
#
# \param palette   Palette in which to store results of quantization.
# \param maxcols   Maximum number of palette entries to use.
# \param pq        \ref RwPalQuant structure holding the quantization tree.
#
# \return The number of palette entries used.
#
# \ref RwPalQuantMatchImage
#
RwInt32
def RwPalQuantResolvePalette(palette, maxcols, pq):
    RwInt32 numcols, uniquecols, i
    origin = [0,0,0,0]

    RWAPIFUNCTION(RWSTRING("RwPalQuantResolvePalette"))
    RWASSERT(palette)
    RWASSERT(maxcols <= RWPALQUANT_MAXCOLOR)
    RWASSERT(pq)

    # cache weightings at every node
    CalcNodeWeights(pq.root, origin, QuantDepth)

    # clear down palette
    for i in range(0, maxcols):
        palette[i].red = 0
        palette[i].green = 0
        palette[i].blue = 0
        palette[i].alpha = 0

    numcols = maxcols
    uniquecols = CountLeafs(pq.root, QuantDepth)
    if uniquecols <= numcols:
        numcols = uniquecols
        ExtractNodes(pq.root, palette, 0, QuantDepth)
    else:
        # divide and conquer
        pq.Mcube[0].col0[RED] = 0
        pq.Mcube[0].col0[GREEN] = 0
        pq.Mcube[0].col0[BLUE] = 0
        pq.Mcube[0].col0[ALPHA] = 0
        pq.Mcube[0].col1[RED] = 1 << QuantDepth
        pq.Mcube[0].col1[GREEN] = 1 << QuantDepth
        pq.Mcube[0].col1[BLUE] = 1 << QuantDepth
        pq.Mcube[0].col1[ALPHA] = 1 << QuantDepth
        BoxStats(pq.Mvol[0], pq.root, pq.Mcube[0])
        pq.Mvv[0] = pq.Mvol[0].var
        for i in range(1, numcols):
            RwInt32 nextsplit,k
            maxvar: "RwReal" = None

            # find best box to split
            nextsplit = -1
            maxvar = 0.0
            for k in range(0, i):
                if pq.Mvv[k] > maxvar:
                    maxvar = pq.Mvv[k]
                    nextsplit = k

            # stop if we couldn't find a box to split
            if nextsplit == -1:
                break

            # split _rwPalQuantRGBABox
            if nCut(pq.root, pq.Mvol[nextsplit], pq.Mcube[nextsplit], pq.Mcube[i]):
                # volume test ensures we won't try to cut one-cell _rwPalQuantRGBABox
                BoxStats(pq.Mvol[nextsplit], pq.root, pq.Mcube[nextsplit])
                BoxStats(pq.Mvol[i], pq.root, pq.Mcube[i])
                pq.Mvv[nextsplit] = pq.Mvol[nextsplit].var
                pq.Mvv[i] = pq.Mvol[i].var
            else:
                # don't try to split this box again
                pq.Mvv[nextsplit] = 0.0
                i -= 1

        # extract the new palette
        for i in range(0, numcols):
            AssignPalIndex(pq.root, pq.Mcube[i], i)
            RepresentativeColor(palette[i], pq.Mvol[i])

    RWRETURN(numcols)

# 
#
# \ingroup rwpalquant
# \ref RwPalQuantMatchImage matches an image to the given quantization
# tree, and writes new palette index image data. This should be called
# after using \ref RwPalQuantResolvePalette.
#
# \param dstpixels     Array of pixels in destination image. When writing
# to an \ref RwImage, use \ref RwImageGetPixels.
# \param dststride     Stride of pixel rows in destination image. For
# an \ref RwImage, use \ref RwImageGetStride.
# \param dstdepth      Bit depth of pixels in destination image. For an
# \ref RwImage, use \ref RwImageGetDepth.
# \param dstPacked     Specifies that the destination pixels should be
# packed together (2 pixels per byte using
# 4-bit palette indices). This should always be
# FALSE when writing to an \ref RwImage.
# \param pq            \ref RwPalQuant structure containing the
# quantization tree to use.
# \param img           Source image to match using the quantization tree.
#
#
# \see RwPalQuantResolvePalette
# \see RwPalQuantTerm
#
void
def RwPalQuantMatchImage(dstpixels, dststride, dstdepth, dstPacked, pq, img):
    RwUInt32 width, x, height, stride, maxcol
    RwUInt8 *pixels, *dstLinePixels
    nodeIndex: "RwUInt8" = None
    Octs: "OctantMap" = None

    RWAPIFUNCTION(RWSTRING("RwPalQuantMatchImage"))
    RWASSERT(dstpixels)
    RWASSERT(pq)
    RWASSERT(img)

    stride = RwImageGetStride(img)
    pixels = RwImageGetPixels(img)
    maxcol = 1 << dstdepth

    # store two pixels per byte if the destination is packed
    # (i.e is a raster not an image)
    if (dstdepth == 4) and (dstPacked == True):
        match RwImageGetDepth(img):
            case 4:
                case 8:
                    palette = RwImageGetPalette(img)
                    height = RwImageGetHeight(img)
                    while height -= 1:
                        srcLinePixels = pixels

                        dstLinePixels = dstpixels

                        width = RwImageGetWidth(img)
                        for x in range(0, width):
                            color = &palette[*srcLinePixels += 1]

                            # map to new index
                            Octs = GetOctAdr(color)
                            nodeIndex = GetIndex(pq.root, Octs, QuantDepth)
                            RWASSERT(nodeIndex < maxcol)

                            if (x) & 1:
                                *dstLinePixels &= 0x0F
                                *dstLinePixels |= (nodeIndex & 0x0F) << 4
                                dstLinePixels += 1
                            else:
                                *dstLinePixels &= 0xF0
                                *dstLinePixels |= nodeIndex & 0x0F

                        pixels += stride
                        dstpixels += dststride
                    break
            case 32:
                height = RwImageGetHeight(img)
                while height -= 1:
                    srcLinePixels = pixels

                    dstLinePixels = dstpixels

                    width = RwImageGetWidth(img)
                    for x in range(0, width):
                        color = srcLinePixels += 1

                        # map to new index
                        Octs = GetOctAdr(color)
                        nodeIndex = GetIndex(pq.root, Octs, QuantDepth)
                        RWASSERT(nodeIndex < maxcol)

                        if (x) & 1:
                            *dstLinePixels &= 0x0F
                            *dstLinePixels |= (nodeIndex & 0x0F) << 4
                            dstLinePixels += 1
                        else:
                            *dstLinePixels &= 0xF0
                            *dstLinePixels |= nodeIndex & 0x0F

                    pixels += stride
                    dstpixels += dststride
                break
    # store one pixel per byte
    else:
        match RwImageGetDepth(img):
            case 4:
                case 8:
                    palette = RwImageGetPalette(img)

                    height = RwImageGetHeight(img)
                    while height -= 1:
                        srcLinePixels = pixels

                        dstLinePixels = dstpixels

                        width = RwImageGetWidth(img)
                        while width -= 1:
                            color = &palette[*srcLinePixels += 1]

                            # map to new index
                            Octs = GetOctAdr(color)
                            nodeIndex = GetIndex(pq.root, Octs, QuantDepth)
                            RWASSERT(nodeIndex < maxcol)
                            *dstLinePixels += 1 = nodeIndex

                        pixels += stride
                        dstpixels += dststride
                    break
            case 32:
                height = RwImageGetHeight(img)
                while height -= 1:
                    srcLinePixels = pixels

                    dstLinePixels = dstpixels

                    width = RwImageGetWidth(img)
                    while width -= 1:
                        color = srcLinePixels += 1

                        # map to new index
                        Octs = GetOctAdr(color)
                        nodeIndex = GetIndex(pq.root, Octs, QuantDepth)
                        RWASSERT(nodeIndex < maxcol)
                        *dstLinePixels += 1 = nodeIndex

                    pixels += stride
                    dstpixels += dststride
                break

    RWRETURNVOID()

# 
#
# \ingroup rwpalquant
# \ref RwPalQuantInit initializes a palette quantization tree structure.
# This will use the current maximum tree depth set by
# \ref RwPalQuantSetMaxDepth. This should not be modified while
# the \ref RwPalQuant structure is in use.
#
# \param pq    Palette quantization structure to be initialized.
#
# \return TRUE on success, FALSE on failure
#
# \see RwPalQuantTerm
#
RwBool
def RwPalQuantInit(pq):
    RwUInt32 i, j, maxval

    RWAPIFUNCTION(RWSTRING("RwPalQuantInit"))
    RWASSERT(pq)

    # lookup mapping (8) bit-patterns to every 4th bit b31->b00 (least to most)
    maxval = 1 << QuantDepth
    for i in range(0, maxval):
        mask = 0

        for j in range(0, QuantDepth):
            mask |= (i & (1 << j)) ? (1 << ((QuantDepth - 1 - j) * 4)) : 0
        splice[i] = mask

    pq.cubefreelist = RwFreeListCreate(len(_rwPalQuantOctNode), 1024, len(RwUInt32), rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)
    pq.root = RwFreeListAlloc(pq.cubefreelist, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)
    InitBranch(pq.root.Branch)
    RWRETURN(True)

# 
void: "static" = None
def DeleteOctTree(pq, root, depth):
    i: "int" = None

    RWFUNCTION(RWSTRING("DeleteOctTree"))
    RWASSERT(pq)

    if root:
        # is it a branch?
        if depth > 0:
            for i in range(0, 16):
                DeleteOctTree(pq, root.Branch.dir[i], depth - 1)

        RwFreeListFree(pq.cubefreelist, root)

    RWRETURNVOID()

# 
#
# \ingroup rwpalquant
# \ref RwPalQuantTerm deinitializes a palette quantization tree structure
#
# \param pq  Palette quantization structure to be deinitialized.
#
# \see RwPalQuantInit
#
void
def RwPalQuantTerm(pq):
    RWAPIFUNCTION(RWSTRING("RwPalQuantTerm"))
    RWASSERT(pq)

    DeleteOctTree(pq, pq.root, QuantDepth)
    pq.root = None
    RwFreeListDestroy(pq.cubefreelist)
    RWRETURNVOID()
