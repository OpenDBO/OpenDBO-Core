#ifndef NTL_TERRAIN_SHADER_H
#define NTL_TERRAIN_SHADER_H

// SM3 terrain (graphic option TERRAIN_SHADER, off by default): draws a terrain sector with all of
// its splat layers, the baked sector shadow, the vertex colour, the day/night factor and the linear
// fog in one vs_3_0 / ps_3_0 pass instead of the fixed-function passes of
// _RpNtlWorldD3D9RenderCallback01. With the extra options off it reproduces the original image.
// Falls back to the original path when the device has no shader model 3, a shader cannot be
// created, clip planes are on, or the sector's data is not what the shader expects.

class CNtlWorldSector;
struct RxD3D9InstanceData;
struct RxD3D9ResEntryHeader;

// Graphic options, at start-up and on option apply.
//   filter    : trilinear + anisotropic sampling of the tiled terrain textures (mips built when missing).
//   rangeFog  : fog by true distance to the camera instead of depth (no fog shift when turning the camera).
//   lightPercent 0..100: soft sun shading from the zone's directional light and the terrain slope (0 = off).
//   macro     : low-frequency brightness variation that hides texture tiling.
void NtlSetTerrainShader(bool enabled, bool filter, bool rangeFog, int lightPercent, bool macro);

// The TERRAIN_SHADER option. Check it before preparing the arguments of NtlTerrainShaderDraw.
bool NtlTerrainShaderEnabled();

// TRUE when the sector was drawn; FALSE keeps the original fixed-function path for this draw.
// useShadow: the caller's decision to apply the baked sector shadow (texture present and allowed).
RwBool NtlTerrainShaderDraw(CNtlWorldSector* sector, RxD3D9InstanceData* instance,
	RxD3D9ResEntryHeader* header, RwBool useShadow);

// The sector's terrain textures / geometry are going away.
void NtlTerrainShaderSectorRelease(CNtlWorldSector* sector);

// Device shutdown (world pipeline destruction): releases shaders and cached textures.
void NtlTerrainShaderRelease();

#endif
