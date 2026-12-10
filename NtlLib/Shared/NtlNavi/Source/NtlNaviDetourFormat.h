#ifndef _NTL_NAVI_DETOUR_FORMAT_H_
#define _NTL_NAVI_DETOUR_FORMAT_H_

//////////////////////////////////////////////////////////////////////////
//
// On-disk format of the Detour navigation data (path_navi_detour/<world>/).
// Shared by the GameServer backend (NtlNaviDetour.cpp) and the offline bake
// tool (NtlLib/Shared/NtlNavi/Tools/NaviBake). Little-endian, fixed-width
// fields only, so the same files load on Windows and Linux.
//
//   <world>/navi_detour.idx          sNAVI_DT_INDEX_HEADER + groups + radii
//   <world>/<group>.dtground         ground triangles (the PathEngine ground mesh,
//                                    no agent expansion) + XZ grid index.
//                                    Answers height / valid-position queries.
//   <world>/<group>_<radiusCm>.dtnav Detour navmesh of the walkable area of the
//                                    agent centre for one radius class (PathEngine
//                                    diamond shape, burnt-in obstacles included).
//
// Coordinates are world coordinates (metres): x, y (height), z. PathEngine
// coordinates are centimetres with y and z swapped (see PATH_RATIO).
//
//////////////////////////////////////////////////////////////////////////

#include <stdint.h>

#define NAVI_DT_INDEX_FILE_NAME			"navi_detour.idx"
#define NAVI_DT_GROUND_EXT				"dtground"
#define NAVI_DT_NAVMESH_EXT				"dtnav"

#define NAVI_DT_MAGIC_INDEX				0x4954444Eu		// "NDTI"
#define NAVI_DT_MAGIC_GROUND			0x4754444Eu		// "NDTG"
#define NAVI_DT_MAGIC_NAVMESH			0x4E54444Eu		// "NDTN"

#define NAVI_DT_FORMAT_VERSION			1u

#define NAVI_DT_MAX_RADIUS_CLASSES		8

enum eNAVI_DT_WORLD_TYPE
{
	eNAVI_DT_WORLD_OUTDOOR = 0,
	eNAVI_DT_WORLD_INDOOR = 1
};

#pragma pack( push, 4 )

// Bake parameters (recorded so that a re-bake can be compared and reproduced)
struct sNAVI_DT_BAKE_PARAMS
{
	float			fCellSize;				// Recast cs (m)
	float			fCellHeight;			// Recast ch (m)
	float			fWalkableClimb;			// m
	float			fWalkableHeight;		// m
	int32_t			nTileSizeCells;			// tile edge in cells
	float			fMaxEdgeLen;			// m
	float			fMaxSimplificationError;	// cells
	float			fDetailSampleDist;		// m
	float			fDetailSampleMaxError;	// m
	uint32_t		uiReserved[3];
};

struct sNAVI_DT_INDEX_HEADER
{
	uint32_t		uiMagic;				// NAVI_DT_MAGIC_INDEX
	uint32_t		uiVersion;				// NAVI_DT_FORMAT_VERSION
	uint32_t		uiWorldID;				// path_navi_data folder id
	uint32_t		uiWorldType;			// eNAVI_DT_WORLD_TYPE
	uint32_t		uiRadiusCount;			// radius classes baked (<= NAVI_DT_MAX_RADIUS_CLASSES)
	uint32_t		auiRadiusCm[NAVI_DT_MAX_RADIUS_CLASSES];	// agent radius in cm (worldinfo agency list * 100)
	uint32_t		uiGroupCount;			// sNAVI_DT_INDEX_GROUP entries that follow
	sNAVI_DT_BAKE_PARAMS sParams;
	uint32_t		uiBakeTimeUtc;			// seconds since 1970
	uint32_t		uiReserved[7];
};

struct sNAVI_DT_INDEX_GROUP
{
	uint32_t		uiGroupID;				// PathEngine group id (indoor: 0)
	uint32_t		uiSourceMeshCrc;		// CRC32 of pathengine/<group>.mf the data was baked from
	uint32_t		uiSourceMeshSize;		// bytes of pathengine/<group>.mf
	uint32_t		uiGroundTriCount;
	uint32_t		auiTileCount[NAVI_DT_MAX_RADIUS_CLASSES];	// tiles per radius class (0 = no walkable area)
	float			afBMin[3];
	float			afBMax[3];
};

struct sNAVI_DT_GROUND_HEADER
{
	uint32_t		uiMagic;				// NAVI_DT_MAGIC_GROUND
	uint32_t		uiVersion;
	uint32_t		uiGroupID;
	uint32_t		uiVertCount;			// float[3] each
	uint32_t		uiTriCount;				// uint32[3] each
	float			afBMin[3];
	float			afBMax[3];
	float			fGridCellSize;			// m
	uint32_t		uiGridW;				// cells along x
	uint32_t		uiGridH;				// cells along z
	uint32_t		uiGridRefCount;			// uint32 triangle refs
	uint32_t		uiReserved[4];
	// float  verts[uiVertCount * 3]
	// uint32 tris[uiTriCount * 3]
	// uint32 cellStart[uiGridW * uiGridH + 1]
	// uint32 cellTris[uiGridRefCount]
};

struct sNAVI_DT_NAVMESH_HEADER
{
	uint32_t		uiMagic;				// NAVI_DT_MAGIC_NAVMESH
	uint32_t		uiVersion;
	uint32_t		uiGroupID;
	uint32_t		uiRadiusCm;
	float			afOrig[3];				// dtNavMeshParams
	float			fTileWidth;
	float			fTileHeight;
	int32_t			nMaxTiles;
	int32_t			nMaxPolys;
	uint32_t		uiTileCount;			// sNAVI_DT_NAVMESH_TILE entries that follow
	uint32_t		uiReserved[4];
	// per tile: sNAVI_DT_NAVMESH_TILE + data[uiDataSize] (dtCreateNavMeshData output)
};

struct sNAVI_DT_NAVMESH_TILE
{
	int32_t			nTileX;
	int32_t			nTileY;
	uint32_t		uiDataSize;
};

#pragma pack( pop )

inline uint32_t NaviDtCrc32( const void* pData, size_t nSize, uint32_t uiCrc = 0 )
{
	const unsigned char* p = (const unsigned char*)pData;
	uiCrc = ~uiCrc;
	for ( size_t i = 0; i < nSize; ++i )
	{
		uiCrc ^= p[i];
		for ( int k = 0; k < 8; ++k )
			uiCrc = ( uiCrc >> 1 ) ^ ( 0xEDB88320u & ( 0u - ( uiCrc & 1u ) ) );
	}
	return ~uiCrc;
}

#endif
