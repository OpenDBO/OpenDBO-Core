# -*- coding: utf-8 -*-
"""
DboClient/Tool/TestPathEngine/TestPathEngine.py

Python module, lovingly hand-ported from `DboClient/Tool/TestPathEngine/TestPathEngine.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

# NtlPathEngine
from NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

from NtlMeshFederationBuilder import *  # noqa: F403 (it is fine)
from NtlMeshFederationContainer import *  # noqa: F403 (it is fine)

from NtlMesh import *  # noqa: F403 (it is fine)

# Test
from PerformanceChecker import *  # noqa: F403 (it is fine)
from TestTimer import *  # noqa: F403 (it is fine)
import conio  # surely this is on PyPI

def main() -> "int":
    GetNtlPathEngine().Create( "PathEngine.dll" )

    # Update
    CTBTimer.StartTimer()

    m_fTime: "float" = None
    m_fElapsedTime: "float" = None
    m_fFps: "float" = None

    nX = 29000
    nY = 30000
    nZ = -12712
    #int nX = 53490;
    #int nY = 53980;
    #int nZ = -70;*/

    dX = 30000
    dY = 30000
    GetNtlPathEngine().SeamlessAddAgentSize( 100 )
    GetNtlPathEngine().SeamlessAddAgentSize( 200 )
    GetNtlPathEngine().SeamlessAddAgentSize( 300 )
    GetNtlPathEngine().SeamlessAddAgentSize( 500 )
    GetNtlPathEngine().SeamlessChangeWorld( 12 )
    GetNtlPathEngine().SeamlessUpdatePosition( nX, nY, nZ )

    while True:
        CTBTimer.UpdateTimer()

        m_fTime = CTBTimer.GetAppTime()
        m_fElapsedTime = CTBTimer.GetElapsedTime()
        m_fFps = CTBTimer.GetFps()

        GetNtlPathEngine().Update( m_fElapsedTime )

        # Update 후의 Keyboard 인풋
        if _kbhit():
            match _getch():
                case '8':
                    nY += dY
                    GetNtlPathEngine().SeamlessUpdatePosition( nX, nY, nZ )
                break
                case '4':
                    nX -= dX
                    GetNtlPathEngine().SeamlessUpdatePosition( nX, nY, nZ )
                break
                case '2':
                    nY -= dY
                    GetNtlPathEngine().SeamlessUpdatePosition( nX, nY, nZ )
                break
                case '6':
                    nX += dX
                    GetNtlPathEngine().SeamlessUpdatePosition( nX, nY, nZ )
                break
                case '5':
                    GetNtlPathEngine().SeamlessPathFinding( 100, nX, nY, nZ, nX + 300, nY + 100, nZ)
                break
                case _:
                    break

    GetNtlPathEngine().Destroy()
    #	return 0;
    #}
    # std::vector <int> vecAgent;
    # vecAgent.push_back( 100 );
    # vecAgent.push_back( 200 );
    # vecAgent.push_back( 300 );
    # vecAgent.push_back( 500 );
    #
    # CNtlMeshFederationBuilder builder;
    # CPerformanceChecker perf;
    #
    # perf.Run();
    # builder.BuildFederation_FromWorldMesh( "12/0", 1000000, 500000, true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/10", 25600, 6400, true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/14", 25600, 6400, true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/15", 25600, 6400, true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/21", 25600, 6400, true, true, vecAgent  );
    #//builder.BuildFederation_FromWorldMesh( "0/22", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/23", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/26", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/27", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/28", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/29", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/30", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/31", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/34", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/35", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/36", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/37", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/38", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/39", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/42", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/43", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/44", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/45", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/46", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/47", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/52", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/53", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/54", 25600, 6400 , true, true, vecAgent );
    #//builder.BuildFederation_FromWorldMesh( "0/55", 25600, 6400 , true, true, vecAgent );
    #
    #perf.Stop();

    #CNtlPathEngineLog::GetInstance()->Log( "Perfomance Checker : TileSize 25600 Overlap 3200 build time : %f", perf.GetLastTime() );

    return 0
