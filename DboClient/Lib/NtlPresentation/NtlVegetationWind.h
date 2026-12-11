#ifndef NTL_VEGETATION_WIND_H
#define NTL_VEGETATION_WIND_H

struct RpAtomic;

// Optional wind on vegetation (graphic options VEGETATION_WIND, WIND_STRENGTH 0..100; off by default).
//
//   grass   CNtlPLPlant::RenderSector draws every plant instance inside a GrassScope: the whole model
//           sways, weighted by the height above its root (roots stay planted), with gust fronts that
//           travel downwind across the map and a phase of its own per instance.
//   trees   NtlAtomicRender opens a FoliageScope for alpha-tested map-object atomics: only the draws
//           whose texture has alpha (leaves, needles, bush cards) move, a subtle canopy sway plus leaf
//           flutter above the lower third of the model; trunks, branches and other materials are static.
//
// How: while a scope is open, the D3D9 driver's pre-draw hook (_rwD3D9WindPreDrawHook, before
// every draw) swaps the fixed-function vertex stage of an eligible draw for a vs_2_0 shader
// (NtlVegetationWindShader.h) that reproduces RenderWare's fixed-function lighting, material
// sources and vertex fog from the cached device state; the pixel side (texture stages, alpha test,
// blending, stencil, table fog) stays the device's own. Any draw whose
// state the shader does not reproduce (texture coordinate generation or transforms, extra texture
// stages, spot lights, vertex blending, clip planes outside the grass pass, another vertex shader,
// unknown vertex layout) is drawn exactly as before. Nothing runs without vs_2_0.
namespace NtlVegetationWind
{
    // Graphic options (start-up and option apply). strength 0..100, 50 = default sway.
    void SetOptions(bool enabled, int strength);

    // Grass pass of one sector. 'worldClipPlane' (a, b, c, d) is the plant clip plane already set on device plane 0
    // (D3DRS_CLIPPLANEENABLE = 1); it is moved to clip space for the shader draws and restored after.
    struct GrassScope
    {
        bool m_on;
        explicit GrassScope(const float* worldClipPlane);
        ~GrassScope();
        // Height of the next model drawn (object units, from its root): the bending profile.
        void SetModelHeight(float height);
    };

    // One map-object atomic drawn by NtlAtomicRender with these RpNtlAtomic flags.
    struct FoliageScope
    {
        bool m_on;
        FoliageScope(RpAtomic* atomic, unsigned int ntlAtomicFlags);
        ~FoliageScope();
    };

    // Engine shutdown (world pipeline destruction): releases the shaders.
    void Release();
}

#endif
