void WavePatch_ComputeWaterReflectionTexCoords(WavePatch* patch) {
    Vec cam;
    f32 nearZ;
    f32 halfFov;
    f32 halfH;
    f32 halfW;
    f32 negNearZ;
    f32 left;
    f32 top;
    f32 scaleX;
    f32 scaleY;
    f32 p00;
    f32 p02;
    f32 p11;
    f32 p12;
    s32 i;
    s32 j;
    s32 n;
    Vec* v;
    Vec* normal;
    f32* uv;
    f32 depth;
    f32 k;
    f32 nx;
    f32 nz;
    Vec d;
    f32 dot;
    Vec r;
    Vec view;
    f32 w;
    PAD_STACK(32);

    if (WaterReflectionEnabled) {
        cam.x = Cameras[PlayerWindowToRender].camPos.x;
        cam.y = Cameras[PlayerWindowToRender].camPos.y;
        cam.z = Cameras[PlayerWindowToRender].camPos.z;
        nearZ = Cameras[PlayerWindowToRender].nearZ;
        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;
        halfH = halfW = nearZ * (sinf(halfFov) / cosf(halfFov));
        negNearZ = -nearZ;
        top = halfH + Cameras[PlayerWindowToRender].tiltMaybe;
        scaleY = (1.0f / -(2.0f * halfH)) * (480.0f / pRenderMode->efbHeight);
        halfW *= (f32)pRenderMode->fbWidth / (f32)pRenderMode->efbHeight;
        left = Cameras[PlayerWindowToRender].field9_0x60 - halfW;
        scaleX = (1.0f / (2.0f * halfW)) * ((f32)pRenderMode->fbWidth / (f32)pRenderMode->fbWidth);
        p00 = WavePatchProjMtx[0][0];
        p02 = WavePatchProjMtx[0][2];
        p11 = WavePatchProjMtx[1][1];
        p12 = WavePatchProjMtx[1][2];
        n = patch->gridDim;
        for (i = 0; i < n; i++) {
            for (j = 0; j < n; j++) {
                v = &patch->vertsCur[i * n + j];
                if (v->y < -5000.0f) {
                    continue;
                }
                normal = &patch->nbtCur[(i * n + j) * 3];
                uv = &patch->tex1Cur[(i * n + j) * 2];
                view.x = v->x - cam.x;
                view.y = v->y - cam.y;
                view.z = v->z - cam.z;
                depth = -(view.x * WavePatchViewMtx[2][0] + view.y * WavePatchViewMtx[2][1] +
                          view.z * WavePatchViewMtx[2][2]);
                if (depth < 0.0f) {
                    continue;
                }
                if (depth > 3500.0f) {
                    depth = 3500.0f;
                }
                k = depth / 3500.0f;
                nx = k * (0.15f * normal->x * Cameras[PlayerWindowToRender].currentFov / 80.0f);
                nz = k * (0.15f * normal->z * Cameras[PlayerWindowToRender].currentFov / 80.0f);
                if (ABS(nx) > 0.03f) {
                    nx = nx < 0.0f ? -0.03f : 0.03f;
                }
                if (ABS(nz) > 0.03f) {
                    nz = nz < 0.0f ? -0.03f : 0.03f;
                }
                d.x = cam.x - v->x;
                d.z = cam.z - v->z;
                d.y = cam.y - (CurrentWaterLevel + k * (CurrentWaterLevel - v->y));
                dot = 2.0f * (d.x * nx + d.y * normal->y + d.z * nz);
                r.x = nx * dot - d.x;
                r.y = -(normal->y * dot - d.y);
                r.z = nz * dot - d.z;
                view.x = -(WavePatchViewMtx[0][0] * r.x + WavePatchViewMtx[0][1] * r.y + WavePatchViewMtx[0][2] * r.z);
                view.y = WavePatchViewMtx[1][0] * r.x + WavePatchViewMtx[1][1] * r.y + WavePatchViewMtx[1][2] * r.z;
                view.z = WavePatchViewMtx[2][0] * r.x + WavePatchViewMtx[2][1] * r.y + WavePatchViewMtx[2][2] * r.z;
                if (view.z < negNearZ) {
                    view.x = p00 * view.x + p02 * view.z;
                    view.y = p11 * view.y + p12 * view.z;
                    w = 1.0f / -view.z;
                    view.x *= w;
                    view.y *= w;
                    uv[0] = 0.5f * (1.0f + view.x);
                    uv[1] = 0.5f * (1.0f - view.y);
                } else {
                    uv[0] = scaleX * (view.x - left);
                    uv[1] = scaleY * (view.y - top);
                }
            }
        }
    }
}
