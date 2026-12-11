#include "precomp_ntlpresentation.h"
#include <d3d9.h>
#include "NtlTerrainLod.h"

#include <math.h>
#include <vector>

#include "ntlworldcommon.h"
#include "ntlworldplugin.h"
#include "NtlWorldSector.h"
#include "NtlPLGlobal.h"


namespace
{
// Level k draws every 2^k-th vertex inside the sector. Level 0 is the original mesh (never built here).
const int kLevelCount = 4;
// Distance (metres, horizontal, from the camera to the nearest point of the sector) where each level starts.
// Level 1 at 256 m: inside it the terrain is exactly the original. 896 m is only reached with a larger field ring.
const float kLevelStart[kLevelCount] = { 0.0f, 256.0f, 512.0f, 896.0f };
// A sector changes level only once it is this far past the threshold, in either direction.
const float kHysteresis = 24.0f;

struct SLevel
{
	IDirect3DIndexBuffer9* ib;
	int triangles;
};
SLevel g_Levels[kLevelCount] = {};
int g_BuiltTiles = 0;    // WorldSectorTileNum the buffers were built for (0 = none)
bool g_BuildFailed = false;
bool g_Enabled = false;

// Current level of every sector of the world, row-major like CNtlWorldFieldManager::GetSectorIdx.
std::vector<unsigned char> g_SectorLevel;

void ReleaseLevels()
{
	for (int k = 0; k < kLevelCount; ++k)
	{
		if (g_Levels[k].ib)
			g_Levels[k].ib->Release();
		g_Levels[k].ib = NULL;
		g_Levels[k].triangles = 0;
	}
	g_BuiltTiles = 0;
}

// Index list of one level of an N x N tile grid ((N + 1)^2 vertices, row-major, index = x + z * (N + 1)).
class CLevelBuilder
{
public:
	CLevelBuilder(int tiles, int stride) : m_N(tiles), m_V(tiles + 1), m_S(stride) {}

	void Build(std::vector<WORD>& out)
	{
		m_Out = &out;
		const int n = m_N / m_S; // coarse cells per side, >= 2

		// Interior: coarse quads that do not touch the sector border, split like the original quads.
		for (int cz = 1; cz < n - 1; ++cz)
		{
			for (int cx = 1; cx < n - 1; ++cx)
			{
				const int x0 = cx * m_S, z0 = cz * m_S, x1 = x0 + m_S, z1 = z0 + m_S;
				Tri(x0, z0, x1, z1, x0, z1);
				Tri(x1, z1, x0, z0, x1, z0);
			}
		}

		// Border: one strip per side between the full-resolution outer edge and the coarse inner edge.
		for (int side = 0; side < 4; ++side)
			Strip(side, n);
	}

private:
	int m_N, m_V, m_S;
	std::vector<WORD>* m_Out;

	// (t along the side, d into the sector) -> grid coordinates.
	void Map(int side, int t, int d, int& x, int& z) const
	{
		switch (side)
		{
		case 0: x = t; z = d; break;              // z = 0 edge
		case 1: x = t; z = m_N - d; break;        // z = N edge
		case 2: x = d; z = t; break;              // x = 0 edge
		default: x = m_N - d; z = t; break;       // x = N edge
		}
	}

	// Outer chain: t = 0..N at d = 0 (every vertex). Inner chain: t = S..N-S at d = S (n - 1 vertices).
	// Rungs only move forward on both chains, so the strip is a valid triangulation of the trapezoid; its
	// end rungs are the diagonals (0,0)-(S,S) etc., which the neighbouring side's strip shares.
	void Strip(int side, int n)
	{
		const int innerLast = n - 2;
		int i = 0, j = 0;
		while (i < m_N || j < innerLast)
		{
			bool advanceOuter;
			if (i >= m_N) advanceOuter = false;
			else if (j >= innerLast) advanceOuter = true;
			else
			{
				// advance the chain whose next segment's midpoint comes first along the side
				const int outerMid2 = 2 * i + 1;                       // (i + i + 1)
				const int innerMid2 = 2 * (m_S + j * m_S) + m_S;       // (tj + tj+1)
				advanceOuter = outerMid2 <= innerMid2;
			}
			int ax, az, bx, bz, cx, cz;
			if (advanceOuter)
			{
				Map(side, i, 0, ax, az);
				Map(side, i + 1, 0, bx, bz);
				Map(side, m_S + j * m_S, m_S, cx, cz);
				++i;
			}
			else
			{
				Map(side, i, 0, ax, az);
				Map(side, m_S + j * m_S, m_S, bx, bz);
				Map(side, m_S + (j + 1) * m_S, m_S, cx, cz);
				++j;
			}
			Tri(ax, az, bx, bz, cx, cz);
		}
	}

	// Same winding as the original sector triangles (counter-clockwise in x/z, see SectorMeshLoadFromFile).
	void Tri(int ax, int az, int bx, int bz, int cx, int cz)
	{
		const int cross = (bx - ax) * (cz - az) - (bz - az) * (cx - ax);
		if (cross == 0)
			return;
		if (cross < 0)
		{
			int t = bx; bx = cx; cx = t;
			t = bz; bz = cz; cz = t;
		}
		m_Out->push_back((WORD)(ax + az * m_V));
		m_Out->push_back((WORD)(bx + bz * m_V));
		m_Out->push_back((WORD)(cx + cz * m_V));
	}
};

bool BuildLevels(int tiles)
{
	ReleaseLevels();
	if (tiles < 4 || (tiles + 1) * (tiles + 1) > 65536)
		return false;

	bool any = false;
	for (int k = 1; k < kLevelCount; ++k)
	{
		const int stride = 1 << k;
		if (tiles % stride != 0 || tiles / stride < 2)
			continue;
		std::vector<WORD> indices;
		indices.reserve(6 * tiles * tiles / (stride * stride) + 12 * tiles);
		CLevelBuilder(tiles, stride).Build(indices);
		if (indices.empty())
			continue;

		IDirect3DIndexBuffer9* ib = NULL;
		if (!RwD3D9IndexBufferCreate((RwUInt32)indices.size(), (void**)&ib) || !ib)
			continue;
		void* dst = NULL;
		if (FAILED(ib->Lock(0, 0, &dst, 0)) || !dst)
		{
			ib->Release();
			continue;
		}
		memcpy(dst, &indices[0], indices.size() * sizeof(WORD));
		ib->Unlock();

		g_Levels[k].ib = ib;
		g_Levels[k].triangles = (int)indices.size() / 3;
		any = true;
	}
	g_BuiltTiles = tiles;
	return any;
}

// Main camera, not the camera of the pass being drawn: a reflection or shadow camera must not change levels.
bool CameraXZ(float& x, float& z)
{
	RwCamera* camera = CNtlPLGlobal::m_RwCamera;
	if (!camera)
		return false;
	RwFrame* frame = RwCameraGetFrame(camera);
	if (!frame)
		return false;
	const RwMatrix* ltm = RwFrameGetLTM(frame);
	if (!ltm)
		return false;
	x = ltm->pos.x;
	z = ltm->pos.z;
	return true;
}

int SectorIndex(const CNtlWorldSector* sector, int sectorNum, int sectorSize, int worldHalf)
{
	const int w = (int)floorf((sector->DatumPoint.x + (float)worldHalf) / (float)sectorSize);
	const int d = (int)floorf((sector->DatumPoint.z + (float)worldHalf) / (float)sectorSize);
	if (w < 0 || d < 0 || w >= sectorNum || d >= sectorNum)
		return -1;
	return w + d * sectorNum;
}
} // namespace

void NtlSetTerrainLod(bool enabled)
{
	g_Enabled = enabled;
}

RwBool NtlTerrainLodDraw(CNtlWorldSector* sector, RxD3D9InstanceData* instance, RxD3D9ResEntryHeader* header)
{
#ifdef dNTL_WORLD_TOOL_MODE
	return FALSE;
#else
	if (!g_Enabled || !sector || !instance || !header || sector->m_IsTileTransparency)
		return FALSE;

	sNtlWorldParam* param = dGET_WORLD_PARAM();
	const int tiles = param->WorldSectorTileNum;
	const int verts = param->WorldSectorVertNum;
	if (tiles <= 0 || verts != tiles + 1 || param->WorldSectorSize <= 0 || param->WorldSectorNum <= 0)
		return FALSE;

	// Only the plain sector grid built by SectorMeshLoadFromFile: one triangle list over every vertex.
	if (header->primType != D3DPT_TRIANGLELIST || header->numMeshes != 1 || !header->indexBuffer ||
		!header->vertexStream[0].vertexBuffer || instance->minVert != 0 ||
		instance->numVertices != (RwUInt32)(verts * verts) || instance->numPrimitives != (RwUInt32)(2 * tiles * tiles))
		return FALSE;

	if (g_BuiltTiles != tiles)
	{
		if (g_BuildFailed && g_BuiltTiles == -tiles)
			return FALSE;
		g_BuildFailed = !BuildLevels(tiles);
		if (g_BuildFailed)
		{
			g_BuiltTiles = -tiles; // remembered: no retry every draw
			return FALSE;
		}
	}

	float camX, camZ;
	if (!CameraXZ(camX, camZ))
		return FALSE;

	const int sectorNum = param->WorldSectorNum;
	const int sectorIdx = SectorIndex(sector, sectorNum, param->WorldSectorSize, param->WorldSizeHalf);
	if (sectorIdx < 0)
		return FALSE;
	if ((int)g_SectorLevel.size() != sectorNum * sectorNum)
		g_SectorLevel.assign((size_t)sectorNum * sectorNum, 0);

	// Horizontal distance from the camera to the nearest point of the sector square.
	const float half = 0.5f * (float)param->WorldSectorSize;
	float dx = fabsf(sector->DatumPoint.x - camX) - half;
	float dz = fabsf(sector->DatumPoint.z - camZ) - half;
	dx = dx > 0.0f ? dx : 0.0f;
	dz = dz > 0.0f ? dz : 0.0f;
	const float dist = sqrtf(dx * dx + dz * dz);

	int level = g_SectorLevel[sectorIdx];
	if (level >= kLevelCount)
		level = 0;
	while (level < kLevelCount - 1 && dist > kLevelStart[level + 1] + kHysteresis)
		++level;
	while (level > 0 && dist < kLevelStart[level] - kHysteresis)
		--level;
	g_SectorLevel[sectorIdx] = (unsigned char)level;

	// A level the grid cannot be split into falls back to the next finer one.
	while (level > 0 && !g_Levels[level].ib)
		--level;
	if (level == 0)
		return FALSE;

	RwD3D9SetStreamSource(0, (IDirect3DVertexBuffer9*)header->vertexStream[0].vertexBuffer, 0, header->vertexStream[0].stride);
	RwD3D9SetIndices(g_Levels[level].ib);
	RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, instance->baseIndex, 0, instance->numVertices, 0, g_Levels[level].triangles);
	param->WorldPolyCnt += g_Levels[level].triangles;
	return TRUE;
#endif
}

void NtlTerrainLodRelease()
{
	// At engine shutdown the device may already be gone: then the buffers went with it.
	if (!RwD3D9GetCurrentD3DDevice())
	{
		for (int k = 0; k < kLevelCount; ++k)
			g_Levels[k].ib = NULL;
		g_BuiltTiles = 0;
	}
	else
		ReleaseLevels();
	g_BuildFailed = false;
	g_SectorLevel.clear();
}
