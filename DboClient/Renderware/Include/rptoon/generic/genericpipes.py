# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/generic/genericpipes.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/generic/genericpipes.c` (200 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from genericedgerender import *  # noqa: F403 (it is fine)
from brutesilhouette import *  # noqa: F403 (it is fine)
from crease import *  # noqa: F403 (it is fine)

RwBool
_rpToonPipelinesCreate(void)
    RWFUNCTION(RWSTRING("_rpToonPipelinesCreate"))

    #
    # Initialize edge renderer
    _rpToonGenericEdgeRenderInit()
    _rpToonBruteSilhouetteInit()

    RWRETURN(True)


RwBool
_rpToonPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpToonPipelinesDestroy"))

    _rpToonBruteSilhouetteClean()
    _rpToonGenericEdgeRenderClean()

    RWRETURN(True)


static RpAtomic *
def ToonAtomicRender(atomic):
    toonGeo: "RpToonGeo" = None
    morph: "RpMorphTarget" = None
    RwV3d *verts, *normals
    faceNormalsInvalid = False
    lineTransform: "RwMatrix" = None

    RWFUNCTION(RWSTRING("ToonAtomicRender"))

    toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic))

    # cell shade set up paint render with custom pipeline
    (*(toonGeo.defAtomicRenderCallback))(atomic)

    # will need to be more clever for skinning/morphing
    morph = RpGeometryGetMorphTarget(RpAtomicGetGeometry(atomic),0)
    RWASSERT(morph != 0)
    verts = RpMorphTargetGetVertices( morph )
    normals = toonGeo.extrusionVertexNormals
    lineTransform = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    _rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic )


    # edge detection & render
    _rpToonGenericEdgeRenderPushState()
    _rpToonBruteSilhouetteRender( toonGeo, verts, normals, faceNormalsInvalid, lineTransform )
    _rpToonCreaseRender( toonGeo, verts, lineTransform )
    _rpToonGenericEdgeRenderPopState()

    RWRETURN(atomic)


void
_rpToonAtomicChainAtomicRenderCallback(RpAtomic *atomic)
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("_rpToonAtomicChainAtomicRenderCallback"))

    RWASSERT(atomic)

    #
    # Don't chain umpteem million times even if the stupid skinning streaming
    # code calls us umpteem million times.
    toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic))

    RWASSERT(toonGeo)

    if RpAtomicGetRenderCallBack(atomic) != ToonAtomicRender:
        toonGeo.defAtomicRenderCallback = RpAtomicGetRenderCallBack(atomic)
        toonGeo.defSectorRenderCallback = None

        RpAtomicSetRenderCallBack(atomic, ToonAtomicRender)

    RWRETURNVOID()


void
_rpToonAtomicChainSkinnedAtomicRenderCallback(RpAtomic *atomic)
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("_rpToonAtomicChainSkinnedAtomicRenderCallback"))

    toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic))

    RWASSERT(toonGeo)

    toonGeo.isSkinned = True

    _rpToonAtomicChainAtomicRenderCallback(atomic)

    RWRETURNVOID()


RwBool
_rpToonAtomicPipelinesAttach( RpAtomic *atomic )
    RWFUNCTION(RWSTRING("_rpToonAtomicPipelinesAttach"))

    _rpToonAtomicChainAtomicRenderCallback(atomic)

    RWRETURN(True)


static RpWorldSector *
def ToonSectorRender(sector):
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("ToonSectorRender"))

    toonGeo = RpToonWorldSectorGetToonGeo(sector)

    # cell shade set up paint render with custom pipeline
    (*(toonGeo.defSectorRenderCallback))(sector)

    # sector might be a space filling one
    if toonGeo.numVerts:
        transform: "RwMatrix" = None

        RwMatrixSetIdentity(transform)

        RWASSERT(sector.vertices and "sector has no vertices!")

        _rpToonUpdateWorldPerspectiveScale(toonGeo)

        _rpToonGenericEdgeRenderPushState()
        _rpToonBruteSilhouetteRender( toonGeo, sector.vertices, toonGeo.extrusionVertexNormals, False, transform )
        _rpToonCreaseRender( toonGeo, sector.vertices, transform )
        _rpToonGenericEdgeRenderPopState()

    RWRETURN(sector)


RwBool
_rpToonSectorPipelinesAttach( RpWorldSector *sector )
    world: "RpWorld" = None
    toonGeo: "RpToonGeo" = None
    lastWorld = 0
    defSectorRenderCallback = 0

    RWFUNCTION(RWSTRING("_rpToonSectorPipelinesAttach"))

    RWASSERT(sector != None)

    toonGeo = RpToonWorldSectorGetToonGeo(sector)

    world = RpWorldSectorGetWorld(sector)
    RWASSERT(world != None)

    if not lastWorld:
        lastWorld = world
        defSectorRenderCallback = RpWorldGetSectorRenderCallBack(world)

    RWASSERT((lastWorld == world) and "multiple worlds TODO")

    toonGeo.defSectorRenderCallback = defSectorRenderCallback

    RpWorldSetSectorRenderCallBack(world, ToonSectorRender)

    toonGeo.defAtomicRenderCallback = None

    RWRETURN(True)
