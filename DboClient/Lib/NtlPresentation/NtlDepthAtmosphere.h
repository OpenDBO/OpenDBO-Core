#ifndef NTL_DEPTH_ATMOSPHERE_H
#define NTL_DEPTH_ATMOSPHERE_H

struct RwCamera;

// Optional depth atmosphere (graphic option ATMOSPHERE, off by default): height fog in the
// zone's own fog / sky colours, aerial perspective and a soft dissolve of the far-clip cut.
// One ps_3_0 pass (NtlDepthAtmosphereShader.h) that reads the INTZ world depth of the RW
// driver (RwD3D9WorldDepthTexture) and is alpha-blended into the world target in the middle
// of the frame:
//
//   fog layer        -> NoteFog()     the fixed-function fog actually set this frame
//   sky layer        -> NoteSkyDrawn()
//   before the world -> CaptureSky()  copy of the target with only the sky in it (StretchRect)
//   opaque world, water, shoreline
//   Apply()                           <- here, from CNtlPLAtomicSorterContainter::Render
//   sorted transparent objects, effects, particles, names, weather (never fogged by this pass)
//
// The fixed-function fog stays as it is (it also fogs effects and water): the haze only fills
// the range that fog leaves clear, so nothing is fogged twice.
// Nothing is drawn without the INTZ depth (no INTZ support, MSAA), when the world camera does
// not render with the window-size depth (SSAA 2x), without ps_3_0 or when any step fails.
namespace NtlDepthAtmosphere
{
    // Option (strength 0..100: 0 keeps only the far-clip dissolve). Turning it on asks the RW
    // driver for the INTZ world depth and turning it off gives it back and frees the effect:
    // call outside a camera update (start-up, option apply).
    void SetOptions(bool bEnable, int nStrength);
    bool IsEnabled();

    // World pass of the main view: only between these two calls, and only while 'camera' is the
    // current camera, the hooks below do anything (other cameras and tool renders are left alone).
    void BeginWorld(RwCamera* camera);
    void EndWorld();

    void NoteFog(unsigned char red, unsigned char green, unsigned char blue, float start, float end, bool enabled);
    void NoteSkyDrawn();
    void CaptureSky();
    void Apply();

    // D3DPOOL_DEFAULT resources: call before every device Reset and on shutdown.
    void Release();
}

#endif
