# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cTestBed.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cTestBed.cpp` (1113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
from PickPointOnMesh import *  # noqa: F403 (it is fine)
from GraphicsInterfaceRecorder import *  # noqa: F403 (it is fine)
from DrawShapes import *  # noqa: F403 (it is fine)
from TestBedUserData import *  # noqa: F403 (it is fine)
from interface.MeshRenderInfo import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iOSInterface import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iControlInterface import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.PlaySounds import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cAgent import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from common.Containers.SwapOut import *  # noqa: F403 (it is fine)
from common.MemoryTracking_Interface import *  # noqa: F403 (it is fine)
from libs..TestBed_Interface.cObstacleRenderInfo import *  # noqa: F403 (it is fine)


class cAgentRenderPreprocess:
    self._position: "cPosition" = None
    self._height: "tSigned32" = None
    float _precisionX, _precisionY
    self._countDownToRecording: "tSigned32" = None
    self._recorder: "cGraphicsInterfaceRecorder" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _countDownToRecording = 4
        _recorder = 0
    def __del__(self):
        del _recorder

    def render(self, agent, position, height, precisionX, precisionY) -> None:
        if position != _position or height != _height or precisionX != _precisionX or precisionY != _precisionY:
            _position = position
            _height = height
            _precisionX = precisionX
            _precisionY = precisionY
            _countDownToRecording = 4
        if _countDownToRecording > 1:
            DrawAgentWithPrecision(nSingletons.testBed().getGIP(), FromI(agent).refPlacedShape(), nSingletons.testBed().refMesh().heightAtPosition(position), height, precisionX, precisionY)
            _countDownToRecording -= 1
            return
        if _countDownToRecording == 1:
            del _recorder
            _recorder = cGraphicsInterfaceRecorder(nSingletons.testBed().getGIP())
            DrawAgentWithPrecision(_recorder, FromI(agent).refPlacedShape(), nSingletons.testBed().refMesh().heightAtPosition(position), height, precisionX, precisionY)
            _countDownToRecording = 0
        _recorder.play()

cTestBedUserData&
def meshUserData(self):
    return *cTestBedUserData(_mesh.getTestBedUserData())

def __init__(self, ip):
    cip(ip.getcontrolinterface()),
gip(ip.getiGraphicsInterface()),
ip(ip)
    InitCamera(ip.getwinx(), ip.getwiny())
    _cameraPositionSet = False

    _mesh=0
    _pickedThisFrame=False
    _previousMouseValid=False
    # #ifdef PROFILING_ON  (preprocessor? i barely know her)
    _profile=cProfile
    # #endif
    DoRDTSC(_startHigh,_startLow)
        size = len(_clocksBuffer)/len(*_clocksBuffer)
        i: "int" = None
        for i in range(0, size):
            _clocksBuffer[i]=0.0
    _clocksBufferPos=0

    _currentY = 0
    _cachedBoundsRecorder = cGraphicsInterfaceRecorder(gip)
    _cachedBounds2Recorder = cGraphicsInterfaceRecorder(gip)

def __del__(self):
    releaseMesh()
    # #ifdef PROFILING_ON
    del _profile
    # #endif
    del _cachedBoundsRecorder
    del _cachedBounds2Recorder

const char *const*
def getVersionAttributes(self):
    firsttime = True
    static const char *const* attributes
    if firsttime:
        builder: "cAttributesBuilder" = None
        firsttime=False
        builder.add("buildstring", VersionTimeString())
        builder.add("release", MajorRelease())
        builder.add("minor_release", MinorRelease())
        builder.add("interface_major_version", TESTBED_INTERFACE_MAJOR_VERSION)
        builder.add("interface_minor_version", TESTBED_INTERFACE_MINOR_VERSION)
        if MemoryTrackingIsEnabled():
            builder.add("memory_tracking_enabled", "true")
        attributes = builder.get()
    return attributes

def setMesh(self, mesh) -> None:
    if mesh == 0:
        return
    if _mesh:
        releaseMesh()
    _mesh = cMesh(mesh)
    if _mesh.getTestBedUserData() == 0:
        _mesh.setTestBedUserData(cTestBedUserData)
        meshUserData()._meshRenderInfo = cMeshRenderInfo
        meshUserData()._meshRenderInfo.build(_mesh.ref3D(),gip)
        GenerateMeshLOSPreprocess(_mesh.ref3D(), meshUserData()._losPreprocess)
    _pickedThisFrame = False
    _cachedBoundsValid = False
    _cachedBounds2Valid = False
    _cachedBoundsToggle = False

def setMesh(self, filename) -> None:
    mesh: "iMesh" = None
        buffer: "char" = None
        size: "long" = None
        buffer = loadBinary(filename, size)
        mesh = nSingletons.pathEngineI().loadMeshFromBuffer("tok", buffer, size, 0)
        freeBuffer(buffer)

    if mesh == 0:
        return
    if _mesh:
        releaseMesh()
    _mesh = cMesh(mesh)
    if _mesh.getTestBedUserData() == 0:
        _mesh.setTestBedUserData(cTestBedUserData)

        # Test
        meshUserData()._meshRenderInfo = cMeshRenderInfo
        meshUserData()._meshRenderInfo.build(_mesh.ref3D(),gip)
        GenerateMeshLOSPreprocess(_mesh.ref3D(), meshUserData()._losPreprocess)

        #// Build Obstacle RenderInfo
        if not meshUserData()._baseCircuitsRecorder:
            baseCircuits = _mesh.generateOldStyleBaseCircuitsForBaseObstacles()

            meshUserData()._obstacleRednerInfo = cObstacleRenderInfo
            meshUserData()._obstacleRednerInfo.Build( *baseCircuits, gip, _mesh.refTranslation() )
            meshUserData()._obstacleRednerInfo.BuildVertexBuffer()

    _pickedThisFrame = False
    _cachedBoundsValid = False
    _cachedBounds2Valid = False
    _cachedBoundsToggle = False

def releaseMesh(self) -> None:
    if _mesh == 0:
        return
    _expansionRecorders.deleteAll()
    _smallConvexRecorders.deleteAll()
    _agentRenderPreprocess.deleteAll()

    _mesh = 0

def zoomExtents(self) -> None:
    if _mesh == 0:
        return
    ZoomExtents(_mesh.ref3D(), ip.getwinx(), ip.getwiny())
    gip.setCamera(g_target_position.data, g_camera_angle1, g_camera_angle2, g_camera_distance)
    _cameraPositionSet = True

def receiveKeyMessage(self) -> "char":
    message = cip.getkeymessage()
    #    if(message && message[0]=='d' && message[1]=='P'
    #        && getKeyState("_CONTROL") && getKeyState("_LSHIFT"))
    #    {
    #        PROFILER_START(100000);
    #    }
    #    if(message && message[0]=='d' && message[1]=='E'
    #        && getKeyState("_CONTROL") && getKeyState("_LSHIFT"))
    #    {
    #        PROFILER_STOP;
    ##ifdef PROFILING_ON
    #        cProfileBuffer::m_theinstance.build(*_profile);
    ##endif
    #    }
    return message
def getKeyState(self, keystring) -> "bool":
    return cip.getkeystate(keystring)!=0
def getLeftMouseState(self) -> "bool":
    return cip.getlmbdown()!=0
def getRightMouseState(self) -> "bool":
    return cip.getrmbdown()!=0

def getMouseScreenPosition(self, screenx, screeny) -> None:
    screenx=cip.getmousex()
    screeny=cip.getmousey()
def getMouseScreenDelta(self, screendx, screendy) -> None:
    if cip.getversion(1,2)==1:
        if _previousMouseValid:
            screendx=cip.getmousex()-_previousMouseX
            screendy=cip.getmousey()-_previousMouseY
        else:
            screendx=0
            screendy=0
    else:
        screendx=cip.getMouseDX()
        screendy=cip.getMouseDY()
    _previousMouseX=cip.getmousex()
    _previousMouseY=cip.getmousey()
    _previousMouseValid=True



def positionAtMouse(self) -> "cPosition":
    if not _mesh:
        return cPosition()

    if _pickedThisFrame:
        return _pickPosition

    pick_position: "cPosition" = None

    _pickScreenX=cip.getmousex()
    _pickScreenY=cip.getmousey()

    picked = PickPointOnMesh<tMesh_3D>( meshUserData()._losPreprocess, _mesh.ref3D(), _mesh.refTranslation(), GetCameraPosition(), ReverseProject(_pickScreenX, _pickScreenY), pick_position )

    if not picked:
        pick_position.cell=-1

    _pickedThisFrame=True
    _pickPosition = pick_position

    return pick_position

def positionAtMouse(self, screenx, screeny) -> "cPosition":
    if not _mesh:
        return cPosition()

    if _pickedThisFrame:
        return _pickPosition

    pick_position: "cPosition" = None

    _pickScreenX=screenx
    _pickScreenY=screeny

    picked = PickPointOnMesh<tMesh_3D>( meshUserData()._losPreprocess, _mesh.ref3D(), _mesh.refTranslation(), GetCameraPosition(), ReverseProject(_pickScreenX, _pickScreenY), pick_position )

    if not picked:
        pick_position.cell=-1

    _pickedThisFrame=True
    _pickPosition = pick_position

    return pick_position

def setColour(self, colour) -> None:
    gip.setColour(colour)
def setColourRGB(self, r, g, b) -> None:
    gip.setColour_RGB(r,g,b)



def drawMesh(self) -> None:
    if _mesh:
        gip.setZBias(0.0)
        i: "tSigned32" = None
        for i in range(0, _mesh.ref3D().faces()):
            meshUserData()._meshRenderInfo.drawFace(i)

void
def drawMeshEdges(self):
    if _mesh:
        gip.setZBias(-0.2)
        f = _mesh.ref3D().beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not f.isExternal():
                continue
            e = tMesh_3D.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                meshUserData()._meshRenderInfo.drawEdge(e.twin().index())
            while e.toNextInFace():
                pass  # TODO(snake): port the rest of this
            while (f += 1).valid():
                pass  # TODO(snake): port the rest of this
        void
def draw3DMeshInternalEdges(self):
    if _mesh:
        gip.setZBias(-0.2)

        #        const std::vector<tSigned32>* terrainLayers = _mesh->getTerrainLayersVector();

        f = _mesh.ref3D().beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if f.isExternal():
                continue
            #            if(terrainLayers && (*terrainLayers)[f.index()] != -1)
            #            {
            #                continue;
            #            }
            e = tMesh_3D.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if e.twin().face().isExternal():
                    continue
                meshUserData()._meshRenderInfo.drawEdge(e.index())
            while e.toNextInFace():
                pass  # TODO(snake): port the rest of this
            while (f += 1).valid():
                pass  # TODO(snake): port the rest of this


        def drawMeshExpansion(self, shape) -> None:
            if not _mesh:
                return
            if not shape:
                return
            if not _mesh.shapeCanCollide(shape):
                return
            cs = cShape(shape)
            gip.setZBias(-0.2)
            index = cs.getPreprocessIndex()
            if not _expansionRecorders[index]:
                _expansionRecorders.set(index, cGraphicsInterfaceRecorder(gip))
                cuts = _mesh.refEdgeExpansion(cs)
                DrawMeshCutSequence(cuts, _expansionRecorders[index], _mesh.refTranslation())
                cp = _mesh.refCollisionPreprocess(index)
                if _mesh.shapeCanPathfind(shape):
                    pp = _mesh.refPathfindPreprocess(index)
                    if pp.smallConvexWereSplit():
                        DrawShapes( *pp.getNonSmallConvex(), _expansionRecorders[index], _mesh.refTranslation() )
                    else:
                        DrawShapes( cp.refBaseObstacleExpansions(), _expansionRecorders[index], _mesh.refTranslation() )
                else:
                    DrawShapes( cp.refBaseObstacleExpansions(), _expansionRecorders[index], _mesh.refTranslation() )
            _expansionRecorders[index].play()
def drawAgent(self, agent, height) -> None:
    drawAgentWithPrecision(agent, height, 0., 0.)
def drawShape(self, shape, position, height) -> None:
    if not _mesh:
        return
    if not shape:
        return
    if position.cell<0:
        return
    gip.setZBias(0.0)
    placedShape: "cConvexPoly" = None
    tPoint p(position.x, position.y, WORLD_RANGE)
    FromI(shape).refCS().offset(p, placedShape)
    DrawAgentWithPrecision( gip, placedShape, _mesh.heightAtPosition(position), height, 0., 0. )
void
def drawAgentHeading(self, agent, size, height, heading):
    if not _mesh:
        return
    if not agent:
        return
    position = agent.getPosition()
    if position.cell<0:
        return
    gip.setZBias(-0.45)
    DrawAgentArrowWithPrecision(gip, position, heading, _mesh.heightAtPosition(position), float(size), height, 0., 0.)
def drawPath(self, path) -> None:
    if not path:
        return
    points = path.size()
    if points == 0:
        return
    pointArray = path.getPositionArray()
    i: "tSigned32" = None
    gip.setZBias(-0.2)
    for i in range(0, points - 1):
        cInternalPosition start, end
        _mesh.convertPosition(pointArray[i], start)
        _mesh.convertPosition(pointArray[i + 1], end)
        tLine l(start.p, end.p)
        f = FaceAtEndOfLine<tMesh>(start.f, l)
        if f == end.f:
            drawLine(pointArray[i], pointArray[i + 1])
        else:
            startHeight = _mesh.heightAtPositionF(pointArray[i])
            endHeight = _mesh.heightAtPositionF(pointArray[i + 1])
            cVector3F start3F(float(start.p.getX()), float(start.p.getY()), startHeight)
            cVector3F end3F(float(end.p.getX()), float(end.p.getY()), endHeight)
            Draw3DLine(gip, start3F, end3F)
def drawPosition(self, position, size) -> None:
    if not _mesh:
        return
    if position.cell<0:
        return
    gip.setZBias(-0.45)

    Draw3DCross( gip, cVector3F(float(position.x), float(position.y), float(_mesh.heightAtPosition(position))), float(size) )
def drawLine(self, start, end) -> None:
    if not _mesh:
        return
    if start.cell<0:
        return
    startP = tPoint(start.x, start.y, WORLD_RANGE)
    endP = tPoint(end.x, end.y, WORLD_RANGE)

    if startP == endP:
        return

    startIP: "cInternalPosition" = None
    _mesh.convertPosition(start, startIP)

    f3D = refMesh().refTranslation().translate(startIP.f, startIP.p)

    gip.setZBias(-0.35)
    DrawLineOnGround(nSingletons.testBed().getGIP(), f3D, tLine(startP, endP), SIDE_RIGHT)




void
def drawSquareBounds(self, start, distance):
    if not _mesh:
        return
    if start.cell < 0:
        return
    if distance <= 0:
        return
    startIP: "cInternalPosition" = None
    _mesh.convertPosition(start, startIP)
    containedFaces: "list" = None
    gip.setZBias(-0.35)

    #    cHandle<tMeshCircuits> bounds = new tMeshCircuits;
    #    GetSquareBounds(startIP, distance, containedFaces, *bounds);
    #    DrawMeshCircuits(*bounds, gip, _mesh->refTranslation());

    cConvexPoly clippedBoundsShape(startIP.p, distance, WORLD_RANGE + 1)
    bounds: "tMeshCircuits" = None
    CircuitsForOverlappingPolygon(startIP.f, clippedBoundsShape, containedFaces, bounds)
    DrawMeshCircuits(bounds, gip, _mesh.refTranslation())

void
def drawRangeBounds(self, bounds):
    if bounds.minX < -WORLD_RANGE or bounds.maxX > WORLD_RANGE:
        Error("NonFatal", "cTestBed::drawRangeBounds(): bounds extend outside supported world range.")
        return  # outside range declared below
    if bounds.minY < -WORLD_RANGE or bounds.maxY > WORLD_RANGE:
        Error("NonFatal", "cTestBed::drawRangeBounds(): bounds extend outside supported world range.")
        return  # outside range declared below

    if _cachedBoundsValid and _cachedBounds == bounds:
        _cachedBoundsRecorder.play()
        return
    if _cachedBounds2Valid and _cachedBounds2 == bounds:
        _cachedBounds2Recorder.play()
        return
    if bounds.maxX <= bounds.minX or bounds.maxY <= bounds.minY:
        Error("NonFatal", "cTestBed::drawRangeBounds(): bad bounds.")
        return
    if not _mesh:
        return
    x = bounds.maxX - bounds.minX
    if x < 2:
        Error("NonFatal", "cTestBed::drawRangeBounds(): maxX - minX must be >= 2.")
        return  # pathological case where we can't make a poly that contains it's origin
    x /= 2
    x += bounds.minX
    y = bounds.maxY - bounds.minY
    if y < 2:
        Error("NonFatal", "cTestBed::drawRangeBounds(): maxY - minY must be >= 2.")
        return  # pathological case where we can't make a poly that contains it's origin
    y /= 2
    y += bounds.minY
    pointArray = tPoint[4]
    pointArray[0] = tPoint(bounds.minX, bounds.minY, WORLD_RANGE)
    pointArray[1] = tPoint(bounds.minX, bounds.maxY, WORLD_RANGE)
    pointArray[2] = tPoint(bounds.maxX, bounds.maxY, WORLD_RANGE)
    pointArray[3] = tPoint(bounds.maxX, bounds.minY, WORLD_RANGE)
    cConvexPoly boundsPoly(4, pointArray)
    containedFaces: "list" = None
    boundsCircuits = tMeshCircuits
    CircuitsForInfiniteCylinder( _mesh.ref2D(), boundsPoly, containedFaces, *boundsCircuits )

    gip.setZBias(-0.35)
    #    DrawMeshCircuits(*bounds, gip, _mesh->refTranslation());
    if not _cachedBoundsValid or not _cachedBoundsToggle:
        _cachedBoundsValid = True
        _cachedBounds = bounds
        _cachedBoundsRecorder.clear()
        DrawMeshCircuits(*boundsCircuits, _cachedBoundsRecorder, _mesh.refTranslation())
        _cachedBoundsRecorder.play()
        _cachedBoundsToggle = True
    else:
        _cachedBounds2Valid = True
        _cachedBounds2 = bounds
        _cachedBounds2Recorder.clear()
        DrawMeshCircuits(*boundsCircuits, _cachedBounds2Recorder, _mesh.refTranslation())
        _cachedBounds2Recorder.play()
        _cachedBoundsToggle = False


def drawAgentExpansion(self, agent, expandedby) -> None:
    if not _mesh:
        return
    if not agent or not expandedby:
        return
    if not _mesh.shapeCanCollide(expandedby):
        return
    gip.setZBias(-0.35)
    c_agent = cAgent(agent)
    #    {
    #        const cAgentPreprocess &preprocess=c_agent->refAgentPreprocess();
    #        const std::list<tFace> &list=preprocess.refContainedExternalFaces();
    #        std::list<tFace>::const_iterator i;
    #        for(i=list.begin();i!=list.end();++i)
    #        {
    #            tFace_3D f;
    #            _mesh->getFaceOnOverlapped(*i,f);
    #            tEdge_3D e=tMesh_3D::beginEdge(f);
    #            do
    #            {
    #                _meshRenderInfo->drawEdge(e.index());
    #            }
    #            while(e.toNextInFace());
    #        }
    #    }
    c_expandedby = cShape(expandedby)
        rp = c_agent.getRenderPreprocess(c_expandedby.getPreprocessIndex())
        qc = _mesh.enterQuery()
        DrawMeshCircuits(rp.refCircuits(), gip, _mesh.refTranslation())
        _mesh.exitQuery(qc)



def printText8by16(self, x, y, text) -> None:
    rg = gip.newText_8By16(x, y, text)
    gip.render_ScreenSpace(rg)
def printTextLine(self, x, text) -> None:
    rg = gip.newText_8By16(x, _currentY, text)
    gip.render_ScreenSpace(rg)
    _currentY += 16

def update(self) -> None:
    PROFILER_SCOPE("TESTBEDUPDATE")
        tUnsigned32 end_high,end_low
        double start,end
        DoRDTSC(end_high,end_low)
        start=_startHigh
        start*=4294967296.0
        start+=_startLow
        end=end_high
        end*=4294967296.0
        end+=end_low
        end-=start

        size = len(_clocksBuffer)/len(*_clocksBuffer)

        _clocksBuffer[_clocksBufferPos += 1]=end
        if _clocksBufferPos==size:
            _clocksBufferPos=0

        total = 0
            i: "int" = None
            for i in range(0, size):
                total+=_clocksBuffer[i]

        #            char buffer[100];
        #            sprintf(buffer,"average clocks=%011.0f",total/size);
        #            printText8by16(10,10,buffer);
    if ShouldCameraTargetBeDisplayed():
        setColour("white")
        Draw3DCross(gip,g_target_position,20.0)
    if not _cameraPositionSet:
        CameraControl(cip, ip)
        gip.setCamera(g_target_position.data, g_camera_angle1, g_camera_angle2, g_camera_distance)

    if ip.isMinimised():
        ip.update_DontBeginScene()
        while ip.isMinimised():
            ip.sleep(400)
            ip.update_Redraw()
            #            ip->update_NoDraw();
        ip.beginScene()

    ip.update()
    _cameraPositionSet = False
    _pickedThisFrame=False

    _currentY = 0

    DoRDTSC(_startHigh,_startLow)




void
def drawIntegerCrossesAround(self, position, radius, cross_size):
    invalid()

def draw3DFace(self, f) -> None:
    if _mesh:
        meshUserData()._meshRenderInfo.drawFace(f.index())
def draw3DEdge(self, e) -> None:
    if _mesh:
        meshUserData()._meshRenderInfo.drawEdge(e.index())

void
def drawBurntInObstacles(self):
    #..... draw base obstacles directly instead
    if not _mesh:
        return

    if meshUserData()._obstacleRednerInfo:
        meshUserData()._obstacleRednerInfo.Render()

    # if(!meshUserData()._baseCircuitsRecorder)
    # {
    # cHandle<tMeshCircuits> baseCircuits = _mesh->generateOldStyleBaseCircuitsForBaseObstacles();
    # meshUserData()._baseCircuitsRecorder = new cGraphicsInterfaceRecorder(gip);
    # DrawMeshCircuits(*baseCircuits, meshUserData()._baseCircuitsRecorder, _mesh->refTranslation());
    # }
    # meshUserData()._baseCircuitsRecorder->play();

void
def drawSmallConvexExpansions(self, shape):
    if not _mesh:
        return
    if not shape:
        return
    if not _mesh.shapeCanPathfind(shape):
        return
    cs = cShape(shape)
    gip.setZBias(-0.2)
    index = cs.getPreprocessIndex()
    if not _smallConvexRecorders[index]:
        _smallConvexRecorders.set(index, cGraphicsInterfaceRecorder(gip))
        pp = _mesh.refPathfindPreprocess(index)
        if pp.smallConvexWereSplit():
            DrawShapes( *pp.getSmallConvexOnOriginal(), _smallConvexRecorders[index], _mesh.refTranslation() )
        #        const tMeshCircuits& circuits = _mesh->refSmallConvexExpansion(cs);
        #        DrawMeshCircuits(circuits, _smallConvexRecorders[index], _mesh->refTranslation());
    _smallConvexRecorders[index].play()

void
def drawAgentsInContext(self, context, height):
    if not context:
        return
    i: "tSigned32" = None
    for i in range(0, context.getNumberOfAgents()):
        drawAgent(context.getAgent(i), height)

void
def lookAt(self, target, angle, elevation, distance):
    if not _mesh:
        return
    cVector3F target3D( float(target.x), float(target.y), float(_mesh.heightAtPosition(target)) )
    LookAt(target3D, angle, elevation, distance)
    gip.setCamera(g_target_position.data, g_camera_angle1, g_camera_angle2, g_camera_distance)
    _cameraPositionSet = True

bool
def meshObstructsCamera(self):
    if not _mesh:
        return False
    if g_camera_distance < 30.0:
        return False
    start = GetCameraPosition()
    toTarget = g_target_position - start
    fractionAlong = (g_camera_distance - 30.0) / g_camera_distance
    end = start + toTarget * fractionAlong
    nLineCollidesWithTriangle.cLinePreprocess line(start, end)
    faceIndex: "tSigned32" = None
    return LineCollidesWithMesh(line, meshUserData()._losPreprocess, faceIndex)
void
def setAdditiveBlending(self, alpha):
    gip.setAdditiveBlending(alpha)
void
def setOpaque(self):
    gip.setOpaque()

void
def drawAgentWithPrecision(self, agent, height, precisionX, precisionY):
    if not _mesh:
        return
    if not agent:
        return
    position = agent.getPosition()
    if position.cell < 0:
        return
    gip.setZBias(0.0)

    index = FromI(agent).getIndexInMesh()

    if not _agentRenderPreprocess[index]:
        _agentRenderPreprocess.set(index, cAgentRenderPreprocess)
    _agentRenderPreprocess[index].render(agent, position, height, precisionX, precisionY)
void
def drawAgentHeadingWithPrecision(self, agent, size, height, heading, precisionX, precisionY):
    if not _mesh:
        return
    if not agent:
        return
    position = agent.getPosition()
    if position.cell<0:
        return
    gip.setZBias(-0.45)
    DrawAgentArrowWithPrecision( gip, position, heading, _mesh.heightAtPosition(position), float(size), height, precisionX, precisionY )

void
def lookAtWithPrecision(self, target, precisionX, precisionY, angle, elevation, distance):
    if not _mesh:
        return
    cVector3F target3D( float(target.x) + precisionX, float(target.y) + precisionY, float(_mesh.heightAtPosition(target)) )
    LookAt(target3D, angle, elevation, distance)
    gip.setCamera(g_target_position.data, g_camera_angle1, g_camera_angle2, g_camera_distance)
    _cameraPositionSet = True

tSigned32
def createSound(self, fileName, numberOfBuffers):
    return CreateSound(fileName, numberOfBuffers)
void
def playSound(self, index):
    if index >= 0:
        PlaySoundZ(index)

tSigned32
def loadSplashImage(self, fileName):
    return gip.loadImage(fileName)
void
def displaySplashImage(self, x, y, imageIndex):
    rg = gip.newSplashImage(x, y, imageIndex)
    gip.render_ScreenSpace(rg)
void
def displaySplashImage_Centred(self, imageIndex):
    rg = gip.newSplashImage(imageIndex)
    gip.render_ScreenSpace(rg)

void
def update_DontBeginScene(self):
    if ShouldCameraTargetBeDisplayed():
        setColour("white")
        Draw3DCross(gip,g_target_position,20.0)
    if not _cameraPositionSet:
        CameraControl(cip, ip)
        gip.setCamera(g_target_position.data, g_camera_angle1, g_camera_angle2, g_camera_distance)
    ip.update_DontBeginScene()
    _cameraPositionSet = False
    _pickedThisFrame=False
    _currentY = 0
void
def update_Redraw(self):
    ip.update_Redraw()
    #    _cameraPositionSet = false;
    #    _pickedThisFrame=false;
void
def beginScene(self):
    ip.beginScene()
