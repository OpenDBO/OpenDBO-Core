#ifndef NTL_SOFT_PARTICLES_H
#define NTL_SOFT_PARTICLES_H

// Soft particles (graphic option SOFT_PARTICLES, off by default; SOFT_PARTICLE_RANGE in cm):
// effect sprites fade out where they meet the ground and the walls instead of being cut by a
// hard line, using the INTZ world depth of the RW D3D9 driver.
//
// Every effect draw passes through the device's draw entries, including the prebuilt RenderWare
// plugins (rpptank / rpprtstd) and the release draw macros, so while the option is on the four
// draw entries of the device vtable are routed through this module (RwD3D9HookDraws,
// d3d9device.c). Outside BeginEffect / EndEffect the hooks only forward.
// Inside, a draw whose fixed-function setup is recognised (FVF or declaration with position +
// diffuse + uv, no vertex or pixel shader, lighting off, stage 0 colour / alpha ops among
// SELECTARG / MODULATE / ADD / SUBTRACT on texture / diffuse / texture factor, stage 1 disabled,
// depth test on and depth write off, SRCALPHA / INVSRCALPHA, SRCALPHA / ONE, ONE / ONE,
// ONE / INVSRCALPHA, ONE / INVSRCCOLOR or a multiplicative blend, linear fog) is drawn once
// through the ps_3_0 path with the depth unbound and the depth test done in the shader; anything
// else is drawn by the original call, unchanged.
//
// Never without INTZ, without shader model 3, outside the world camera, when the world camera
// does not render with the INTZ world depth (MSAA mode, SSAA 2x), or for decals, meshes, post
// effects, traces and weapon upgrade glows (they lie on a surface on purpose).
namespace NtlSoftParticles
{
    // Graphic options (start-up and option apply). rangeCm: depth over which a sprite fades in
    // in front of the scene, 5..400 centimetres.
    void SetOptions(bool enabled, int rangeCm);

    // Every frame outside the camera update (CNtlPostEffectCamera::PostCameraBeginUpdate): asks
    // for the sampleable depth and installs the draw hooks when the option is on.
    void BeginFrame();

    // Around the render of one effect component (CNtlInstanceEffect::Render). BeginEffect returns
    // false (and EndEffect must not be called) when the component is drawn the original way.
    bool BeginEffect(int systemType);
    void EndEffect();

    // Before every device Reset and on shutdown.
    void Release();
}

#endif
