#ifndef NTL_TERRAIN_LOD_H
#define NTL_TERRAIN_LOD_H

// Terrain LOD (graphic option TERRAIN_LOD): distant terrain sectors are drawn with
// shared index buffers that skip vertices of the sector's own vertex buffer (stride 2 / 4 / 8). Render-only:
// the sector geometry, its vertex buffer and every CPU copy (picking, height queries, collision, the baked
// shadow pass, weather) stay full resolution; only the index list handed to DrawIndexedPrimitive changes.
//
// Crack-free without looking at the neighbours: every level keeps the outer ring of the sector at full
// resolution (each border vertex is used) and zips it to the coarse interior with one strip per side, so two
// sectors always meet on the same vertices whatever level each one is at, and there is no T-junction inside.
// Per-sector hysteresis (24 m) keeps a sector from flipping level at a threshold.
//
// Off by default. Never in the world tools, on tile-transparent sectors (holes would be smeared by the coarse
// triangles) or when the instanced data is not the plain sector grid.

struct RxD3D9InstanceData;
struct RxD3D9ResEntryHeader;
class CNtlWorldSector;

// Graphic option (start-up and option apply).
void NtlSetTerrainLod(bool enabled);

// TRUE when the sector was drawn at a reduced level; FALSE: the caller draws the original full mesh.
RwBool NtlTerrainLodDraw(CNtlWorldSector* sector, RxD3D9InstanceData* instance, RxD3D9ResEntryHeader* header);

// World pipeline destruction: releases the shared index buffers.
void NtlTerrainLodRelease();

#endif
