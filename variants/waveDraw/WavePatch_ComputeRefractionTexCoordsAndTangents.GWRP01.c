void WavePatch_ComputeRefractionTexCoordsAndTangents(WavePatch* patch) {
    f32 halfW;
    f32 offsetX;
    f32 offsetY;
    f32 camX;
    f32 camY;
    f32 camZ;
    f32 halfH;
    f32 centerX;
    f32 centerY;
    f32 distortX;
    f32 distortZ;
    f32 distortion;
    f32 top;
    f32 nearZ;
    f32 halfFov;
    f32 nearH;
    f32 nearW;
    f32 nearTop;
    f32 nearLeft;
    f32 scaleX;
    f32 scaleY;
    f32 p00;
    f32 p02;
    f32 p11;
    f32 p12;
    f32 fovScale;
    f32 wobble;
    s32 i;
    s32 n;
    s32 j;
    Vec* v;
    Vec* nbt;
    f32* uv;
    f32 depth;
    f32 x;
    f32 y;
    f32 z;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 w;
    f32 px;
    f32 py;
    f32 dx;
    f32 dy;
    f32 dz;
    PAD_STACK(0xC);

    if (!WaterRefractionEnabled) {
        if (WaterBumpMappingEnabled) {
            n = patch->gridDim;
            for (i = 0; i < n; i++) {
                for (j = 0; j < n; j++) {
                    if (patch->vertsCur[i * n + j].y < -5000.0f) {
                        continue;
                    }
                    nbt = &patch->nbtCur[(i * n + j) * 3];
                    if (nbt[0].x != 0.0f || nbt[0].y != 0.0f || nbt[0].z != 0.0f) {
                        ComputeWaveTangents(nbt);
                    }
                }
            }
        }
    } else {
        distortion = LERP(CurWeatherParams->refractionDistortion[0], CurWeatherParams->refractionDistortion[1],
                          RaceProgress);
        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);
        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth;
        centerX = halfW + CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth;
        halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight;
        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);
        if (NumHumanPlayers == 2 && NextGameState != 8 && NextGameState != 9) {
            top = PlayerWindowToRender == 0 ? -(pRenderMode->efbHeight >> 2) : pRenderMode->efbHeight >> 2;
            centerY = PlayerWindowToRender == 0 ? 0.25f : 0.75f;
        } else {
            top = CurWindowViewports[PlayerWindowToRender].top;
            centerY = halfH + top / pRenderMode->efbHeight;
        }
        camX = Cameras[PlayerWindowToRender].camPos.x;
        camY = Cameras[PlayerWindowToRender].camPos.y;
        camZ = Cameras[PlayerWindowToRender].camPos.z;
        nearZ = Cameras[PlayerWindowToRender].nearZ;
        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;
        nearH = nearW = nearZ * (sinf(halfFov) / cosf(halfFov));
        p00 = WavePatchProjMtx[0][0];
        p02 = WavePatchProjMtx[0][2];
        p11 = WavePatchProjMtx[1][1];
        p12 = WavePatchProjMtx[1][2];
        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;
        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight);
        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;
        nearW *= WINDOW_ASPECT(PlayerWindowToRender);
        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;
        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth);
        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth;
        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / 80.0f;
        n = patch->gridDim;
        for (i = 0; i < n; i++) {
            wobble = RefractionWobble[(GameStateFrameCounter + i) & 15];
            for (j = 0; j < n; j++) {
                v = &patch->vertsCur[i * n + j];
                if (v->y < -5000.0f) {
                    continue;
                }
                nbt = &patch->nbtCur[(i * n + j) * 3];
                uv = &patch->tex0Cur[(i * n + j) * 2];
                dx = v->x - camX;
                dy = v->y - camY;
                dz = v->z - camZ;
                depth = -(dx * WavePatchViewMtx[2][0] + dy * WavePatchViewMtx[2][1] + dz * WavePatchViewMtx[2][2]);
                if (depth < 0.0f) {
                    continue;
                }
                if (WaterBumpMappingEnabled && (nbt[0].x != 0.0f || nbt[0].y != 0.0f || nbt[0].z != 0.0f)) {
                    ComputeWaveTangents(nbt);
                }
                depth *= 1.0f / 20000;
                if (depth > 0.25f) {
                    depth = 0.25f;
                }
                x = v->x - depth * fovScale * (3500.0f * (nbt[0].x + distortX * wobble));
                y = v->y;
                z = v->z - depth * fovScale * (3500.0f * (nbt[0].z + distortZ * wobble));
                vx = WavePatchViewMtx[0][0] * x + WavePatchViewMtx[0][1] * y + WavePatchViewMtx[0][2] * z +
                     WavePatchViewMtx[0][3];
                vy = WavePatchViewMtx[1][0] * x + WavePatchViewMtx[1][1] * y + WavePatchViewMtx[1][2] * z +
                     WavePatchViewMtx[1][3];
                vz = WavePatchViewMtx[2][0] * x + WavePatchViewMtx[2][1] * y + WavePatchViewMtx[2][2] * z +
                     WavePatchViewMtx[2][3];
                if (vz < -nearZ) {
                    w = -vz;
                    px = (p00 * vx + p02 * vz) / w;
                    py = (p11 * vy + p12 * vz) / w;
                    uv[0] = centerX + px * halfW;
                    uv[1] = centerY + -py * halfH;
                    if (uv[0] < centerX - halfW) {
                        uv[0] -= 0.5f * (uv[0] - (centerX - halfW));
                    } else if (uv[0] > centerX + halfW) {
                        uv[0] -= 0.5f * (uv[0] - (centerX + halfW));
                    }
                    if (uv[1] < centerY - halfH) {
                        uv[1] -= 0.5f * (uv[1] - (centerY - halfH));
                    } else if (uv[1] > centerY + halfH) {
                        uv[1] -= 0.5f * (uv[1] - (centerY + halfH));
                    }
                } else {
                    uv[0] = offsetX + vx * scaleX;
                    uv[1] = offsetY + vy * scaleY;
                }
            }
        }
    }
}
