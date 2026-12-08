---
name: video_edit_threejs
description: >
  Up-to-date Three.js r186 knowledge (WebGL & WebGPU/TSL) for 3D scenes,
  lighting, camera moves, animation, geometry, materials, shaders, textures,
  post-processing, asset loading/optimization, interaction, React Three Fiber,
  and performance in video/motion-graphics production.
---

# Three.js Skills (Consolidated Reference Hub)

Consolidated from `CloudAI-X/threejs-skills` (targets Three.js r186, covering both `WebGLRenderer` and `WebGPURenderer` + TSL).

Read the relevant reference file(s) below before writing Three.js code so imports, tone mapping, lighting units, post-processing, and disposal patterns stay current.

## Topic Routing

| Topic | When to read | Reference |
| --- | --- | --- |
| **Fundamentals** | Scene setup, fog, cameras, renderer, tone mapping, animation loop, transforms, cleanup | [threejs-fundamentals](references/threejs-fundamentals/SKILL.md) |
| **Animation** | Keyframe, skeletal & morph-target animation, procedural motion, glTF clips & blending | [threejs-animation](references/threejs-animation/SKILL.md) |
| **Lighting** | Light types, physical units, shadow maps, HDR environment lighting, shadow acne fixes | [threejs-lighting](references/threejs-lighting/SKILL.md) |
| **Geometry** | Built-in shapes, 3D text, vertex buffers, merging, instancing, point clouds & lines | [threejs-geometry](references/threejs-geometry/SKILL.md) |
| **Materials** | Unlit, PBR, toon, point/line materials, blending, stencil, WebGPU node materials | [threejs-materials](references/threejs-materials/SKILL.md) |
| **Shaders** | Custom GLSL vertex/fragment shaders, uniforms, shader chunks, porting GLSL to TSL | [threejs-shaders](references/threejs-shaders/SKILL.md) |
| **Textures** | Image loading, color spaces, UV transforms, canvas/HDR/KTX2 textures, render targets | [threejs-textures](references/threejs-textures/SKILL.md) |
| **Post-Processing** | Composer pass chains, bloom, depth of field, ambient occlusion, color grading | [threejs-postprocessing](references/threejs-postprocessing/SKILL.md) |
| **Loaders** | Loading glTF (Draco/meshopt/KTX2), textures, HDR/EXR maps, caching & disposal | [threejs-loaders](references/threejs-loaders/SKILL.md) |
| **Asset Pipeline** | Shrinking glTF assets with `gltf-transform`, Draco/meshopt/KTX2/WebP/AVIF, `gltfjsx` | [threejs-asset-pipeline](references/threejs-asset-pipeline/SKILL.md) |
| **Interaction** | Raycasting, camera controls, transform gizmos, drag, hover, box selection | [threejs-interaction](references/threejs-interaction/SKILL.md) |
| **React Three Fiber** | `@react-three/fiber` & `@react-three/drei` JSX scenes, frame loops, hooks | [threejs-react-three-fiber](references/threejs-react-three-fiber/SKILL.md) |
| **Performance** | Render stats, draw call reduction, LOD, fill rate, shadows, GPU compute particles | [threejs-performance](references/threejs-performance/SKILL.md) |
