# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tiff.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tiff.h` (440 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tiff.h#1 $

#
# Copyright (c) 1988-1997 Sam Leffler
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

# #ifndef _TIFF_  (preprocessor? i barely know her)
_TIFF_ = True
#
# Tag Image File Format (TIFF)
#
# Based on Rev 6.0 from:
# Developer's Desk
# Aldus Corporation
# 411 First Ave. South
# Suite 200
# Seattle, WA  98104
# 206-622-5500
TIFF_VERSION = 42

TIFF_BIGENDIAN = 0x4d4d
TIFF_LITTLEENDIAN = 0x4949

# #ifndef _TIFF_DATA_TYPEDEFS_
_TIFF_DATA_TYPEDEFS_ = True
#
# Intrinsic data types required by the file format:
#
# 8-bit quantities	int8/uint8
# 16-bit quantities	int16/uint16
# 32-bit quantities	int32/uint32
# strings		unsigned char*
# #ifdef __STDC__
int8 = signed char
/* NB: non-ANSI compilers may not grok */
# #else
int8 = char
# #endif
uint8 = unsigned char
int16 = short
# typedef	unsigned short uint16;	/* sizeof (uint16) must == 2 */
# #if defined(__alpha) || (defined(_MIPS_SZLONG) && _MIPS_SZLONG == 64) || defined (SKY) /* sky has 64 bit longs! */
int32 = int
# typedef	unsigned int uint32;	/* sizeof (uint32) must == 4 */
# #else
int32 = long
# typedef	unsigned long uint32;	/* sizeof (uint32) must == 4 */
# #endif
# #endif /* _TIFF_DATA_TYPEDEFS_ */

# For TIFFReassignTagToIgnore
enum TIFFIgnoreSense /* IGNORE tag table */
    TIS_STORE,
    TIS_EXTRACT,
    TIS_EMPTY

# typedef	struct  (no idea what this block is)
if True:
    uint16 tiff_magic; /* magic number (defines byte order) */
    tiff_version: "uint16" = None
    /* TIFF version number */
    tiff_diroff: "uint32" = None
    /* byte offset to first directory */

#
# TIFF Image File Directories are comprised of
# a table of field descriptors of the form shown
# below.  The table is sorted in ascending order
# by tag.  The values associated with each entry
# are disjoint and may appear anywhere in the file
# (so long as they are placed on a word boundary).
#
# If the value is 4 bytes or less, then it is placed
# in the offset field to save space.  If the value
# is less than 4 bytes, it is left-justified in the
# offset field.
# typedef	struct  (no idea what this block is)
if True:
    tdir_tag: "uint16" = None
    /* see below */
    tdir_type: "uint16" = None
    /* data type
    see below */
    tdir_count: "uint32" = None
    /* number of items
    length in spec */
    tdir_offset: "uint32" = None
    /* byte offset to field data */

#
# NB: In the comments below,
# - items marked with a + are obsoleted by revision 5.0,
# - items marked with a ! are introduced in revision 6.0.
# - items marked with a % are introduced post revision 6.0.
# - items marked with a $ are obsoleted by revision 6.0.

#
# Tag data type information.
#
# Note: RATIONALs are the ratio of two 32-bit integer values.
# typedef	enum  (no idea what this block is)
if True:
    TIFF_NOTYPE = 0, /* placeholder */
    TIFF_BYTE = 1, /* 8-bit unsigned integer */
    TIFF_ASCII = 2, /* 8-bit bytes w/ last byte null */
    TIFF_SHORT = 3, /* 16-bit unsigned integer */
    TIFF_LONG = 4, /* 32-bit unsigned integer */
    TIFF_RATIONAL = 5, /* 64-bit unsigned fraction */
    TIFF_SBYTE = 6, /* not 8-bit signed integer */
    TIFF_UNDEFINED = 7, /* not 8-bit untyped data */
    TIFF_SSHORT = 8, /* not 16-bit signed integer */
    TIFF_SLONG = 9, /* not 32-bit signed integer */
    TIFF_SRATIONAL = 10, /* not 64-bit signed fraction */
    TIFF_FLOAT = 11, /* not 32-bit IEEE floating point */
    TIFF_DOUBLE = 12 /* not 64-bit IEEE floating point */

#
# TIFF Tag Definitions.
TIFFTAG_SUBFILETYPE = 254 /* subfile data descriptor */
FILETYPE_REDUCEDIMAGE = 0x1 /* reduced resolution version */
FILETYPE_PAGE = 0x2 /* one page of many */
FILETYPE_MASK = 0x4 /* transparency mask */
TIFFTAG_OSUBFILETYPE = 255 /* +kind of data in subfile */
OFILETYPE_IMAGE = 1 /* full resolution image data */
OFILETYPE_REDUCEDIMAGE = 2 /* reduced size image data */
OFILETYPE_PAGE = 3 /* one page of many */
TIFFTAG_IMAGEWIDTH = 256 /* image width in pixels */
TIFFTAG_IMAGELENGTH = 257 /* image height in pixels */
TIFFTAG_BITSPERSAMPLE = 258 /* bits per channel (sample) */
TIFFTAG_COMPRESSION = 259 /* data compression technique */
COMPRESSION_NONE = 1 /* dump mode */
COMPRESSION_CCITTRLE = 2 /* CCITT modified Huffman RLE */
COMPRESSION_CCITTFAX3 = 3 /* CCITT Group 3 fax encoding */
COMPRESSION_CCITTFAX4 = 4 /* CCITT Group 4 fax encoding */
COMPRESSION_LZW = 5 /* Lempel-Ziv & Welch */
COMPRESSION_OJPEG = 6 /* not 6.0 JPEG */
COMPRESSION_JPEG = 7 /* %JPEG DCT compression */
COMPRESSION_NEXT = 32766 /* NeXT 2-bit RLE */
COMPRESSION_CCITTRLEW = 32771 /* #1 w/ word alignment */
COMPRESSION_PACKBITS = 32773 /* Macintosh RLE */
COMPRESSION_THUNDERSCAN = 32809 /* ThunderScan RLE */
# codes 32895-32898 are reserved for ANSI IT8 TIFF/IT <dkelly@etsinc.com)
COMPRESSION_IT8CTPAD = 32895 /* IT8 CT w/padding */
COMPRESSION_IT8LW = 32896 /* IT8 Linework RLE */
COMPRESSION_IT8MP = 32897 /* IT8 Monochrome picture */
COMPRESSION_IT8BL = 32898 /* IT8 Binary line art */
# compression codes 32908-32911 are reserved for Pixar
COMPRESSION_PIXARFILM = 32908 /* Pixar companded 10bit LZW */
COMPRESSION_PIXARLOG = 32909 /* Pixar companded 11bit ZIP */
COMPRESSION_DEFLATE = 32946 /* Deflate compression */
COMPRESSION_ADOBE_DEFLATE = 8 /* Deflate compression, as recognized by Adobe */
# compression code 32947 is reserved for Oceana Matrix <dev@oceana.com>
COMPRESSION_DCS = 32947 /* Kodak DCS encoding */
COMPRESSION_JBIG = 34661 /* ISO JBIG */
COMPRESSION_SGILOG = 34676 /* SGI Log Luminance RLE */
COMPRESSION_SGILOG24 = 34677 /* SGI Log 24-bit packed */
TIFFTAG_PHOTOMETRIC = 262 /* photometric interpretation */
PHOTOMETRIC_MINISWHITE = 0 /* min value is white */
PHOTOMETRIC_MINISBLACK = 1 /* min value is black */
PHOTOMETRIC_RGB = 2 /* RGB color model */
PHOTOMETRIC_PALETTE = 3 /* color map indexed */
PHOTOMETRIC_MASK = 4 /* $holdout mask */
PHOTOMETRIC_SEPARATED = 5 /* not color separations */
PHOTOMETRIC_YCBCR = 6 /* not CCIR 601 */
PHOTOMETRIC_CIELAB = 8 /* not 1976 CIE L*a*b* */
PHOTOMETRIC_LOGL = 32844 /* CIE Log2(L) */
PHOTOMETRIC_LOGLUV = 32845 /* CIE Log2(u',v') */
TIFFTAG_THRESHHOLDING = 263 /* +thresholding used on data */
THRESHHOLD_BILEVEL = 1 /* b&w art scan */
THRESHHOLD_HALFTONE = 2 /* or dithered scan */
THRESHHOLD_ERRORDIFFUSE = 3 /* usually floyd-steinberg */
TIFFTAG_CELLWIDTH = 264 /* +dithering matrix width */
TIFFTAG_CELLLENGTH = 265 /* +dithering matrix height */
TIFFTAG_FILLORDER = 266 /* data order within a byte */
FILLORDER_MSB2LSB = 1 /* most significant . least */
FILLORDER_LSB2MSB = 2 /* least significant . most */
TIFFTAG_DOCUMENTNAME = 269 /* name of doc. image is from */
TIFFTAG_IMAGEDESCRIPTION = 270 /* info about image */
TIFFTAG_MAKE = 271 /* scanner manufacturer name */
TIFFTAG_MODEL = 272 /* scanner model name/number */
TIFFTAG_STRIPOFFSETS = 273 /* offsets to data strips */
TIFFTAG_ORIENTATION = 274 /* +image orientation */
ORIENTATION_TOPLEFT = 1 /* row 0 top, col 0 lhs */
ORIENTATION_TOPRIGHT = 2 /* row 0 top, col 0 rhs */
ORIENTATION_BOTRIGHT = 3 /* row 0 bottom, col 0 rhs */
ORIENTATION_BOTLEFT = 4 /* row 0 bottom, col 0 lhs */
ORIENTATION_LEFTTOP = 5 /* row 0 lhs, col 0 top */
ORIENTATION_RIGHTTOP = 6 /* row 0 rhs, col 0 top */
ORIENTATION_RIGHTBOT = 7 /* row 0 rhs, col 0 bottom */
ORIENTATION_LEFTBOT = 8 /* row 0 lhs, col 0 bottom */
TIFFTAG_SAMPLESPERPIXEL = 277 /* samples per pixel */
TIFFTAG_ROWSPERSTRIP = 278 /* rows per strip of data */
TIFFTAG_STRIPBYTECOUNTS = 279 /* bytes counts for strips */
TIFFTAG_MINSAMPLEVALUE = 280 /* +minimum sample value */
TIFFTAG_MAXSAMPLEVALUE = 281 /* +maximum sample value */
TIFFTAG_XRESOLUTION = 282 /* pixels/resolution in x */
TIFFTAG_YRESOLUTION = 283 /* pixels/resolution in y */
TIFFTAG_PLANARCONFIG = 284 /* storage organization */
PLANARCONFIG_CONTIG = 1 /* single image plane */
PLANARCONFIG_SEPARATE = 2 /* separate planes of data */
TIFFTAG_PAGENAME = 285 /* page name image is from */
TIFFTAG_XPOSITION = 286 /* x page offset of image lhs */
TIFFTAG_YPOSITION = 287 /* y page offset of image lhs */
TIFFTAG_FREEOFFSETS = 288 /* +byte offset to free block */
TIFFTAG_FREEBYTECOUNTS = 289 /* +sizes of free blocks */
TIFFTAG_GRAYRESPONSEUNIT = 290 /* $gray scale curve accuracy */
GRAYRESPONSEUNIT_10S = 1 /* tenths of a unit */
GRAYRESPONSEUNIT_100S = 2 /* hundredths of a unit */
GRAYRESPONSEUNIT_1000S = 3 /* thousandths of a unit */
GRAYRESPONSEUNIT_10000S = 4 /* ten-thousandths of a unit */
GRAYRESPONSEUNIT_100000S = 5 /* hundred-thousandths */
TIFFTAG_GRAYRESPONSECURVE = 291 /* $gray scale response curve */
TIFFTAG_GROUP3OPTIONS = 292 /* 32 flag bits */
GROUP3OPT_2DENCODING = 0x1 /* 2-dimensional coding */
GROUP3OPT_UNCOMPRESSED = 0x2 /* data not compressed */
GROUP3OPT_FILLBITS = 0x4 /* fill to byte boundary */
TIFFTAG_GROUP4OPTIONS = 293 /* 32 flag bits */
GROUP4OPT_UNCOMPRESSED = 0x2 /* data not compressed */
TIFFTAG_RESOLUTIONUNIT = 296 /* units of resolutions */
RESUNIT_NONE = 1 /* no meaningful units */
RESUNIT_INCH = 2 /* english */
RESUNIT_CENTIMETER = 3 /* metric */
TIFFTAG_PAGENUMBER = 297 /* page numbers of multi-page */
TIFFTAG_COLORRESPONSEUNIT = 300 /* $color curve accuracy */
COLORRESPONSEUNIT_10S = 1 /* tenths of a unit */
COLORRESPONSEUNIT_100S = 2 /* hundredths of a unit */
COLORRESPONSEUNIT_1000S = 3 /* thousandths of a unit */
COLORRESPONSEUNIT_10000S = 4 /* ten-thousandths of a unit */
COLORRESPONSEUNIT_100000S = 5 /* hundred-thousandths */
TIFFTAG_TRANSFERFUNCTION = 301 /* not colorimetry info */
TIFFTAG_SOFTWARE = 305 /* name & release */
TIFFTAG_DATETIME = 306 /* creation date and time */
TIFFTAG_ARTIST = 315 /* creator of image */
TIFFTAG_HOSTCOMPUTER = 316 /* machine where created */
TIFFTAG_PREDICTOR = 317 /* prediction scheme w/ LZW */
TIFFTAG_WHITEPOINT = 318 /* image white point */
TIFFTAG_PRIMARYCHROMATICITIES = 319 /* not primary chromaticities */
TIFFTAG_COLORMAP = 320 /* RGB map for pallette image */
TIFFTAG_HALFTONEHINTS = 321 /* not highlight+shadow info */
TIFFTAG_TILEWIDTH = 322 /* not rows/data tile */
TIFFTAG_TILELENGTH = 323 /* not cols/data tile */
TIFFTAG_TILEOFFSETS = 324 /* not offsets to data tiles */
TIFFTAG_TILEBYTECOUNTS = 325 /* not byte counts for tiles */
TIFFTAG_BADFAXLINES = 326 /* lines w/ wrong pixel count */
TIFFTAG_CLEANFAXDATA = 327 /* regenerated line info */
CLEANFAXDATA_CLEAN = 0 /* no errors detected */
CLEANFAXDATA_REGENERATED = 1 /* receiver regenerated lines */
CLEANFAXDATA_UNCLEAN = 2 /* uncorrected errors exist */
TIFFTAG_CONSECUTIVEBADFAXLINES = 328 /* max consecutive bad lines */
TIFFTAG_SUBIFD = 330 /* subimage descriptors */
TIFFTAG_INKSET = 332 /* not inks in separated image */
INKSET_CMYK = 1 /* not cyan-magenta-yellow-black */
TIFFTAG_INKNAMES = 333 /* not ascii names of inks */
TIFFTAG_NUMBEROFINKS = 334 /* not number of inks */
TIFFTAG_DOTRANGE = 336 /* not 0% and 100% dot codes */
TIFFTAG_TARGETPRINTER = 337 /* not separation target */
TIFFTAG_EXTRASAMPLES = 338 /* not info about extra samples */
EXTRASAMPLE_UNSPECIFIED = 0 /* not unspecified data */
EXTRASAMPLE_ASSOCALPHA = 1 /* not associated alpha data */
EXTRASAMPLE_UNASSALPHA = 2 /* not unassociated alpha data */
TIFFTAG_SAMPLEFORMAT = 339 /* not data sample format */
SAMPLEFORMAT_UINT = 1 /* not unsigned integer data */
SAMPLEFORMAT_INT = 2 /* not signed integer data */
SAMPLEFORMAT_IEEEFP = 3 /* not IEEE floating point data */
SAMPLEFORMAT_VOID = 4 /* not untyped data */
TIFFTAG_SMINSAMPLEVALUE = 340 /* not variable MinSampleValue */
TIFFTAG_SMAXSAMPLEVALUE = 341 /* not variable MaxSampleValue */
TIFFTAG_JPEGTABLES = 347 /* %JPEG table stream */
#
# Tags 512-521 are obsoleted by Technical Note #2
# which specifies a revised JPEG-in-TIFF scheme.
TIFFTAG_JPEGPROC = 512 /* not JPEG processing algorithm */
JPEGPROC_BASELINE = 1 /* not baseline sequential */
JPEGPROC_LOSSLESS = 14 /* not Huffman coded lossless */
TIFFTAG_JPEGIFOFFSET = 513 /* not pointer to SOI marker */
TIFFTAG_JPEGIFBYTECOUNT = 514 /* not JFIF stream length */
TIFFTAG_JPEGRESTARTINTERVAL = 515 /* not restart interval length */
TIFFTAG_JPEGLOSSLESSPREDICTORS = 517 /* not lossless proc predictor */
TIFFTAG_JPEGPOINTTRANSFORM = 518 /* not lossless point transform */
TIFFTAG_JPEGQTABLES = 519 /* not Q matrice offsets */
TIFFTAG_JPEGDCTABLES = 520 /* not DCT table offsets */
TIFFTAG_JPEGACTABLES = 521 /* not AC coefficient offsets */
TIFFTAG_YCBCRCOEFFICIENTS = 529 /* not RGB . YCbCr transform */
TIFFTAG_YCBCRSUBSAMPLING = 530 /* not YCbCr subsampling factors */
TIFFTAG_YCBCRPOSITIONING = 531 /* not subsample positioning */
YCBCRPOSITION_CENTERED = 1 /* not as in PostScript Level 2 */
YCBCRPOSITION_COSITED = 2 /* not as in CCIR 601-1 */
TIFFTAG_REFERENCEBLACKWHITE = 532 /* not colorimetry info */
# tags 32952-32956 are private tags registered to Island Graphics
TIFFTAG_REFPTS = 32953 /* image reference points */
TIFFTAG_REGIONTACKPOINT = 32954 /* region-xform tack point */
TIFFTAG_REGIONWARPCORNERS = 32955 /* warp quadrilateral */
TIFFTAG_REGIONAFFINE = 32956 /* affine transformation mat */
# tags 32995-32999 are private tags registered to SGI
TIFFTAG_MATTEING = 32995 /* $use ExtraSamples */
TIFFTAG_DATATYPE = 32996 /* $use SampleFormat */
TIFFTAG_IMAGEDEPTH = 32997 /* z depth of image */
TIFFTAG_TILEDEPTH = 32998 /* z depth/data tile */
# tags 33300-33309 are private tags registered to Pixar
#
# TIFFTAG_PIXAR_IMAGEFULLWIDTH and TIFFTAG_PIXAR_IMAGEFULLLENGTH
# are set when an image has been cropped out of a larger image.
# They reflect the size of the original uncropped image.
# The TIFFTAG_XPOSITION and TIFFTAG_YPOSITION can be used
# to determine the position of the smaller image in the larger one.
TIFFTAG_PIXAR_IMAGEFULLWIDTH = 33300 /* full image size in x */
TIFFTAG_PIXAR_IMAGEFULLLENGTH = 33301 /* full image size in y */
# Tags 33302-33306 are used to identify special image modes and data
# used by Pixar's texture formats.
TIFFTAG_PIXAR_TEXTUREFORMAT = 33302 /* texture map format */
TIFFTAG_PIXAR_WRAPMODES = 33303 /* s & t wrap modes */
TIFFTAG_PIXAR_FOVCOT = 33304 /* cotanfor env. maps */
TIFFTAG_PIXAR_MATRIX_WORLDTOSCREEN = 33305
TIFFTAG_PIXAR_MATRIX_WORLDTOCAMERA = 33306
# tag 33405 is a private tag registered to Eastman Kodak
TIFFTAG_WRITERSERIALNUMBER = 33405 /* device serial number */
# tag 33432 is listed in the 6.0 spec w/ unknown ownership
TIFFTAG_COPYRIGHT = 33432 /* copyright string */
# IPTC TAG from RichTIFF specifications
TIFFTAG_RICHTIFFIPTC = 33723
# 34016-34029 are reserved for ANSI IT8 TIFF/IT <dkelly@etsinc.com)
TIFFTAG_IT8SITE = 34016 /* site name */
TIFFTAG_IT8COLORSEQUENCE = 34017 /* color seq. [RGB,CMYK,etc] */
TIFFTAG_IT8HEADER = 34018 /* DDES Header */
TIFFTAG_IT8RASTERPADDING = 34019 /* raster scanline padding */
TIFFTAG_IT8BITSPERRUNLENGTH = 34020 /* # of bits in short run */
TIFFTAG_IT8BITSPEREXTENDEDRUNLENGTH = 34021/* # of bits in long run */
TIFFTAG_IT8COLORTABLE = 34022 /* LW colortable */
TIFFTAG_IT8IMAGECOLORINDICATOR = 34023 /* BP/BL image color switch */
TIFFTAG_IT8BKGCOLORINDICATOR = 34024 /* BP/BL bg color switch */
TIFFTAG_IT8IMAGECOLORVALUE = 34025 /* BP/BL image color value */
TIFFTAG_IT8BKGCOLORVALUE = 34026 /* BP/BL bg color value */
TIFFTAG_IT8PIXELINTENSITYRANGE = 34027 /* MP pixel intensity value */
TIFFTAG_IT8TRANSPARENCYINDICATOR = 34028 /* HC transparency switch */
TIFFTAG_IT8COLORCHARACTERIZATION = 34029 /* color character. table */
# tags 34232-34236 are private tags registered to Texas Instruments
TIFFTAG_FRAMECOUNT = 34232 /* Sequence Frame Count */
# tag 34750 is a private tag registered to Adobe?
TIFFTAG_ICCPROFILE = 34675 /* ICC profile data */
# tag 34377 is private tag registered to Adobe for PhotoShop
TIFFTAG_PHOTOSHOP = 34377
# tag 34750 is a private tag registered to Pixel Magic
TIFFTAG_JBIGOPTIONS = 34750 /* JBIG options */
# tags 34908-34914 are private tags registered to SGI
TIFFTAG_FAXRECVPARAMS = 34908 /* encoded Class 2 ses. parms */
TIFFTAG_FAXSUBADDRESS = 34909 /* received SubAddr string */
TIFFTAG_FAXRECVTIME = 34910 /* receive time (secs) */
# tags 37439-37443 are registered to SGI <gregl@sgi.com>
TIFFTAG_STONITS = 37439 /* Sample value to Nits */
# tag 34929 is a private tag registered to FedEx
TIFFTAG_FEDEX_EDR = 34929 /* unknown use */
# tag 65535 is an undefined tag used by Eastman Kodak
TIFFTAG_DCSHUESHIFTVALUES = 65535 /* hue shift correction data */

#
# The following are ``pseudo tags'' that can be
# used to control codec-specific functionality.
# These tags are not written to file.  Note that
# these values start at 0xffff+1 so that they'll
# never collide with Aldus-assigned tags.
#
# If you want your private pseudo tags ``registered''
# (i.e. added to this file), send mail to sam@sgi.com
# with the appropriate C definitions to add.
TIFFTAG_FAXMODE = 65536 /* Group 3/4 format control */
FAXMODE_CLASSIC = 0x0000 /* default, include RTC */
FAXMODE_NORTC = 0x0001 /* no RTC at end of data */
FAXMODE_NOEOL = 0x0002 /* no EOL code at end of row */
FAXMODE_BYTEALIGN = 0x0004 /* byte align row */
FAXMODE_WORDALIGN = 0x0008 /* word align row */
FAXMODE_CLASSF = FAXMODE_NORTC /* TIFF Class F */
TIFFTAG_JPEGQUALITY = 65537 /* Compression quality level */
# Note: quality level is on the IJG 0-100 scale.  Default value is 75
TIFFTAG_JPEGCOLORMODE = 65538 /* Auto RGB<=>YCbCr convert? */
JPEGCOLORMODE_RAW = 0x0000 /* no conversion (default) */
JPEGCOLORMODE_RGB = 0x0001 /* do auto conversion */
TIFFTAG_JPEGTABLESMODE = 65539 /* What to put in JPEGTables */
JPEGTABLESMODE_QUANT = 0x0001 /* include quantization tbls */
JPEGTABLESMODE_HUFF = 0x0002 /* include Huffman tbls */
# Note: default is JPEGTABLESMODE_QUANT | JPEGTABLESMODE_HUFF
TIFFTAG_FAXFILLFUNC = 65540 /* G3/G4 fill function */
TIFFTAG_PIXARLOGDATAFMT = 65549 /* PixarLogCodec I/O data sz */
PIXARLOGDATAFMT_8BIT = 0 /* regular u_char samples */
PIXARLOGDATAFMT_8BITABGR = 1 /* ABGR-order u_chars */
PIXARLOGDATAFMT_11BITLOG = 2 /* 11-bit log-encoded (raw) */
PIXARLOGDATAFMT_12BITPICIO = 3 /* as per PICIO (1.0==2048) */
PIXARLOGDATAFMT_16BIT = 4 /* signed short samples */
PIXARLOGDATAFMT_FLOAT = 5 /* IEEE float samples */
# 65550-65556 are allocated to Oceana Matrix <dev@oceana.com>
TIFFTAG_DCSIMAGERTYPE = 65550 /* imager model & filter */
DCSIMAGERMODEL_M3 = 0 /* M3 chip (1280 x 1024) */
DCSIMAGERMODEL_M5 = 1 /* M5 chip (1536 x 1024) */
DCSIMAGERMODEL_M6 = 2 /* M6 chip (3072 x 2048) */
DCSIMAGERFILTER_IR = 0 /* infrared filter */
DCSIMAGERFILTER_MONO = 1 /* monochrome filter */
DCSIMAGERFILTER_CFA = 2 /* color filter array */
DCSIMAGERFILTER_OTHER = 3 /* other filter */
TIFFTAG_DCSINTERPMODE = 65551 /* interpolation mode */
DCSINTERPMODE_NORMAL = 0x0 /* whole image, default */
DCSINTERPMODE_PREVIEW = 0x1 /* preview of image (384x256) */
TIFFTAG_DCSBALANCEARRAY = 65552 /* color balance values */
TIFFTAG_DCSCORRECTMATRIX = 65553 /* color correction values */
TIFFTAG_DCSGAMMA = 65554 /* gamma value */
TIFFTAG_DCSTOESHOULDERPTS = 65555 /* toe & shoulder points */
TIFFTAG_DCSCALIBRATIONFD = 65556 /* calibration file desc */
# Note: quality level is on the ZLIB 1-9 scale. Default value is -1
TIFFTAG_ZIPQUALITY = 65557 /* compression quality level */
TIFFTAG_PIXARLOGQUALITY = 65558 /* PixarLog uses same scale */
# 65559 is allocated to Oceana Matrix <dev@oceana.com>
TIFFTAG_DCSCLIPRECTANGLE = 65559 /* area of image to acquire */
TIFFTAG_SGILOGDATAFMT = 65560 /* SGILog user data format */
SGILOGDATAFMT_FLOAT = 0 /* IEEE float samples */
SGILOGDATAFMT_16BIT = 1 /* 16-bit samples */
SGILOGDATAFMT_RAW = 2 /* uninterpreted data */
SGILOGDATAFMT_8BIT = 3 /* 8-bit RGB monitor values */
# #endif /* _TIFF_ */
