# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toonmaterial.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toonmaterial.c` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)

rpToonMaterialVersionStamp = 0x67890002
rpToonMaterialVersionStampWithSilhouetteInkIDs = 0x67890002

#
# \defgroup rptoonmaterial RpToonMaterial
# \ingroup rptoon

CHECKSTREAMANDRETURN = lambda success: None
MACRO_START \
{ \
if None == (success):
    \
{ \
RWRETURN(None); \
\
\
MACRO_STOP

#
# C union to synthesise C++ mutable
RpMutableMaterial = union RpMutableMaterial
class RpMutableMaterial:
    self.Ptr: "RpMaterial" = None
    self.constPtr: "RpMaterial" = None

#
# \ingroup rptoonmaterial
# \ref RpToonMaterialCreate Creates a toon material with default values.
#
# \return A pointer to new material or NULL if there is an error.
#
# \see RpToonMaterialDestroy
RpToonMaterial *
def RpToonMaterialCreate():
    mat: "RpToonMaterial" = None

    RWAPIFUNCTION(RWSTRING("RpToonMaterialCreate"))

    mat = RwMalloc( len(RpToonMaterial), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)

    if not mat:
        RWRETURN(0)

    memset(mat, 0, len(RpToonMaterial))

    RWRETURN(mat)

#
# \ingroup rptoonmaterial
# \ref RpToonMaterialDestroy Destroys a Toon Material.
#
# \param mat  The new toon material to destroy.
#
# \return none.
#
# \see RpToonMaterialCreate
void
def RpToonMaterialDestroy(mat):
    RWAPIFUNCTION(RWSTRING("RpToonMaterialDestroy"))

    RwFree(mat)

    RWRETURNVOID()

#
# \ingroup rptoonmaterial
# \ref RpToonMaterialSetPaintID is used to set a paint name to be associated with
# a material.  This paint will then take precedence over the default paint
# associated with an RpToonGeo.
#
# \param mat the material
# \param name the paint name (NULL is allowed)
#
# \see RpToonGeoForAllPaintIDs
# \see RpToonGeoApplyPaintsInPaintDictionary
#
void
def RpToonMaterialSetPaintID(mat, name):
    toonMat: "RpToonMaterial" = None

    RWAPIFUNCTION(RWSTRING("RpToonMaterialSetPaintID"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)
    RWASSERT(mat != 0)

    # create a toon material if we've not got one already
    toonMat = *RPTOONMATERIALGETDATA(mat)

    if not toonMat:
        toonMat = RpToonMaterialCreate()
        *RPTOONMATERIALGETDATA(mat) = toonMat

    if name:
        toonMat.overrideGeometryPaint = True

        #HoDong I do not know if there is a problem to change this number. (Later Test)
        strncpy(toonMat.paintName, name, rwTEXTUREBASENAMELENGTH - 1)
        #strncpy_s(toonMat->paintName, rwTEXTUREBASENAMELENGTH - 1, name, rwTEXTUREBASENAMELENGTH - 1);
    else:
        toonMat.overrideGeometryPaint = False

    RWRETURNVOID()

static void *
def ToonMaterialConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("ToonMaterialConstructor"))
    RWASSERT(object)

    *RPTOONMATERIALGETDATA(object) = None

    RWRETURN(object)

RwInt32: "static" = None
def ToonMaterialStreamGetSize(object, offsetInObject, sizeInObject):
    size = 0
    toonMat: "RpToonMaterial" = None

    RWFUNCTION(RWSTRING("ToonMaterialStreamGetSize"))
    RWASSERT(object)

    toonMat = (const RpToonMaterial *) *RPTOONMATERIALGETCONSTDATA(object)

    if toonMat:
        size = len(RwInt32) /* version stamp */
        + len(RwBool) /* enabled */
        + rwTEXTUREBASENAMELENGTH /* name */
        + len(RwInt32); /* silhouette ink ID */

    RWRETURN(size)

static RwStream *
def ToonMaterialStreamWrite(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    material: "RpMutableMaterial" = None
    toonMat: "RpToonMaterial" = None
    success: "RwStream" = None
    currentVersion = rpToonMaterialVersionStamp

    RWFUNCTION(RWSTRING("ToonMaterialStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    material.constPtr = object
    toonMat = (RpToonMaterial *) *RPTOONMATERIALGETDATA(material.Ptr)

    if toonMat:
        # write an internal version stamp
        success = RwStreamWriteInt32(stream, (const RwInt32 *) currentVersion, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

        # we have a toon material, write out enabled state & name
        success = RwStreamWriteInt32(stream, (const RwInt32 *) toonMat. overrideGeometryPaint, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

        # the paint name
        success = RwStreamWrite(stream, (toonMat.paintName), rwTEXTUREBASENAMELENGTH)
        CHECKSTREAMANDRETURN(success)

        # the silhouette ink ID
        success = RwStreamWriteInt32(stream, (const RwInt32 *) toonMat. silhouetteInkID, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

    RWRETURN(stream)

static RwStream *
def ToonMaterialStreamRead(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    material: "RpMaterial" = None
    toonMat: "RpToonMaterial" = None
    version: "RwInt32" = None
    success: "RwStream" = None

    RWFUNCTION(RWSTRING("ToonMaterialStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)

    material = object
    toonMat = (RpToonMaterial *) *RPTOONMATERIALGETDATA(material)

    # make a toon material if there isn't one already
    if not toonMat:
        toonMat = RpToonMaterialCreate()
        if not toonMat:
            RWRETURN(0)

        *RPTOONMATERIALGETDATA(material) = toonMat

    success = RwStreamReadInt32(stream, version, len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    if version > rpToonMaterialVersionStamp:
        RWERROR((E_RW_BADVERSION, RWSTRING("Incompatible toon material stream version: re-export required")))
        RWRETURN(0)

    success = RwStreamReadInt32(stream, toonMat.overrideGeometryPaint, len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    if toonMat.overrideGeometryPaint or (version >= rpToonMaterialVersionStampWithSilhouetteInkIDs):
        if RwStreamRead( stream, (toonMat.paintName), rwTEXTUREBASENAMELENGTH) != rwTEXTUREBASENAMELENGTH:
            RWRETURN(0)

    if version >= rpToonMaterialVersionStampWithSilhouetteInkIDs:
        success = RwStreamReadInt32(stream, toonMat.silhouetteInkID, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

    RWRETURN(stream)

static void *
def ToonMaterialCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcToonMat: "RpToonMaterial" = None
    dstToonMat: "RpToonMaterial" = None

    RWFUNCTION(RWSTRING("ToonMaterialCopy"))

    srcToonMat = *RPTOONMATERIALGETCONSTDATA(srcObject)
    dstToonMat = *RPTOONMATERIALGETDATA(dstObject)

    if srcToonMat:
        # we have a source material extension, allocate and copy for dst
        if dstToonMat:
            RpToonMaterialDestroy(dstToonMat)

        dstToonMat = RpToonMaterialCreate()

        if not dstToonMat:
            RWRETURN(0)

        # deep copy
        *dstToonMat = *srcToonMat
    else:
        # no source material, destroy dst material if it exists
        RpToonMaterialDestroy(dstToonMat)
        dstToonMat = 0

    # set it to our copied material, whatever it is
    *RPTOONMATERIALGETDATA(dstObject) = dstToonMat

    RWRETURN( dstObject )

static void *
def ToonMaterialDestructor(object, __RWUNUSED__, __RWUNUSED__):
    toonMat: "RpToonMaterial" = None

    RWFUNCTION(RWSTRING("ToonMaterialDestructor"))
    RWASSERT(object)

    toonMat = (RpToonMaterial *) *RPTOONMATERIALGETDATA(object)

    if toonMat:
        RpToonMaterialDestroy(toonMat)

        *RPTOONMATERIALGETDATA(object) = None

    RWRETURN(object)

RwBool
_rpToonMaterialPluginAttach(void)
    success: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpToonMaterialPluginAttach"))

    # Register material plugIn
    _rpToonGlobals.materialOffset =
    RpMaterialRegisterPlugin(len(RpToonMaterial *), rwID_TOONPLUGIN, ToonMaterialConstructor, ToonMaterialDestructor, ToonMaterialCopy)

    RWASSERT(0 < _rpToonGlobals.materialOffset)

    # Attach the stream handling functions
    success = RpMaterialRegisterPluginStream(rwID_TOONPLUGIN, ToonMaterialStreamRead, ToonMaterialStreamWrite, ToonMaterialStreamGetSize)
    RWASSERT(0 < success)

    RWRETURN(success)
