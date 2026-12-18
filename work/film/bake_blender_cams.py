"""Bake all 10 promo camera trajectories into Luotian_v4.blend and run structured Blender motion-state inspection."""
import sys, json, math
from pathlib import Path
import numpy as np

D = Path(__file__).resolve().parent
W = D.parent
O = W.parent / 'outputs'
sys.path.insert(0, str(D))
sys.path.insert(0, str(W / 'blib'))

import bpy
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from shots import names, seconds, shot

CN_TITLES = {
    1: '逸夫楼 · 空中下降与建模天气',
    2: '老校门 · 推进门楣与校名石',
    3: '东北林荫弯道 · 树冠与落叶',
    4: '北侧林荫大道 · 穿行行政楼前',
    5: '海棠水池 · 假山与盛花海棠',
    6: '足球场中圈 · 低角度看南楼',
    7: '报告厅平台 · 远眺操场与塔山',
    8: '逸夫楼台阶 · 国旗与操场全景',
    9: '高空横移 · 报告厅与临崖步廊',
    10: '曲折木桥 · 水面倒影与玉石留止',
}

FPS = 30
SENSOR_H = 24.0  # mm, with sensor_fit='VERTICAL' so angle_y == radians(fov)

def fov_to_lens(fov_deg):
    return (SENSOR_H * 0.5) / math.tan(math.radians(fov_deg) * 0.5)

def expected_cam_rot(eye, aim):
    return (Vector(aim) - Vector(eye)).to_track_quat('-Z', 'Y').to_matrix()

def main():
    blend_path = O / 'Luotian_v4.blend'
    bpy.ops.wm.open_mainfile(filepath=str(blend_path))
    S = bpy.context.scene

    # Cleanly remove any prior run of our promo camera collection so re-running is idempotent
    col_name = '21 ｜ 宣传片十镜运镜'
    if col_name in bpy.data.collections:
        old_col = bpy.data.collections[col_name]
        for ob in list(old_col.objects):
            data = ob.data
            bpy.data.objects.remove(ob, do_unlink=True)
            if data and data.users == 0:
                if isinstance(data, bpy.types.Camera):
                    bpy.data.cameras.remove(data)
                elif isinstance(data, bpy.types.Curve):
                    bpy.data.curves.remove(data)
        bpy.data.collections.remove(old_col)

    col = bpy.data.collections.new(col_name)
    S.collection.children.link(col)

    # Configure scene timing & 4K 16:9 30fps playback baseline matching Promo videos
    S.render.fps = FPS
    S.render.fps_base = 1.0
    S.render.resolution_x = 3840
    S.render.resolution_y = 2160
    S.render.resolution_percentage = 100
    S.frame_start = 1
    S.frame_end = seconds[1] * FPS

    # Record clear separation between Blender camera trajectories and OpenGL shader effects
    S['宣传片运镜说明'] = (
        '集合“21 ｜ 宣传片十镜运镜”包含全部 10 条可编辑相机轨迹、目标点 Empty、视口轨迹线与焦距关键帧（30fps，均从第 1 帧起播）。'
        '首镜建模线框显现、阴雨湿面反射、动态云霞与飘落树叶由独立 OpenGL 渲染管线 work/film/render.py 生成。'
    )

    created = []
    for idx in range(1, 11):
        dur = seconds[idx]
        total_f = dur * FPS
        tag = f'{idx:02d}_{names[idx]}'
        cn = CN_TITLES[idx]
        mode = 'weather' if idx == 1 else 'day'

        # 1. Target Empty (editable aim point)
        tgt_ob = bpy.data.objects.new(f'目标 · {idx:02d} {names[idx]}', None)
        tgt_ob.empty_display_type = 'PLAIN_AXES'
        tgt_ob.empty_display_size = 1.5
        col.objects.link(tgt_ob)

        # 2. Camera with TRACK_TO constraint -> always faces Target Empty cleanly with zero roll
        cam_data = bpy.data.cameras.new(f'运镜 · {idx:02d} {names[idx]}')
        cam_data.sensor_fit = 'VERTICAL'
        cam_data.sensor_height = SENSOR_H
        cam_data.sensor_width = SENSOR_H * 16.0 / 9.0
        cam_data.clip_start = 0.25
        cam_data.clip_end = 3000.0
        cam_data.show_limits = False
        cam_ob = bpy.data.objects.new(f'运镜 · {idx:02d} {cn} ({dur}s · 1-{total_f}f)', cam_data)
        col.objects.link(cam_ob)

        tr = cam_ob.constraints.new(type='TRACK_TO')
        tr.name = '朝向目标'
        tr.target = tgt_ob
        tr.track_axis = 'TRACK_NEGATIVE_Z'
        tr.up_axis = 'UP_Y'

        # Custom metadata for easy editing in Blender Properties panel
        cam_ob['镜头编号'] = idx
        cam_ob['英文代号'] = tag
        cam_ob['时长_秒'] = dur
        cam_ob['帧数_30fps'] = total_f
        cam_ob['成片文件'] = (
            'Promo/01_Yifu_weather.mp4'
            if idx == 1 else f'Promo/{tag}_day.mp4 | Promo/{tag}_sunset.mp4'
        )
        cam_ob['管线分工'] = (
            '相机路径/焦距在 Blender 可直接编辑；建模显现/雨幕/湿面反射/天空光照由 work/film/render.py 程序化驱动。'
            if idx == 1 else '相机路径/焦距在 Blender 可直接编辑；日光/夕阳天空、水面反射与飘叶由 work/film/render.py 程序化驱动。'
        )

        # Keyframe every frame (1..total_f) for 0.000 mm exact parity with rendered 4K frames while remaining directly editable in Blender
        kf_frames = list(range(1, total_f + 1))
        curve_pts = []
        fovs = []
        for f in kf_frames:
            t = (f - 1) / (total_f - 1)
            eye, aim, fov, _, _ = shot(idx, t, mode)
            cam_ob.location = (float(eye[0]), float(eye[1]), float(eye[2]))
            cam_ob.keyframe_insert(data_path='location', frame=f)
            tgt_ob.location = (float(aim[0]), float(aim[1]), float(aim[2]))
            tgt_ob.keyframe_insert(data_path='location', frame=f)
            cam_data.lens = float(fov_to_lens(float(fov)))
            cam_data.keyframe_insert(data_path='lens', frame=f)
            fovs.append(float(fov))
            if f == 1 or f == total_f or (f - 1) % 6 == 0:
                curve_pts.append((float(eye[0]), float(eye[1]), float(eye[2]), 1.0))

        # 3. Viewport-only flight path curve (hidden from render so it never shows up in Cycles!)
        cu = bpy.data.curves.new(f'轨迹 · {idx:02d} {names[idx]}', 'CURVE')
        cu.dimensions = '3D'
        sp = cu.splines.new('POLY')
        sp.points.add(len(curve_pts) - 1)
        for pi, pt in enumerate(curve_pts):
            sp.points[pi].co = pt
        path_ob = bpy.data.objects.new(f'轨迹线 · {idx:02d} {names[idx]}', cu)
        path_ob.hide_render = True
        col.objects.link(path_ob)

        created.append((idx, cam_ob, tgt_ob, path_ob, total_f, min(fovs), max(fovs)))

    # Set active camera to Shot 01 at frame 1 so opening the file shows the hero shot baseline
    S.camera = created[0][1]
    S.frame_set(1)
    bpy.context.view_layer.update()

    # Save updated Blender file with all 10 editable camera trajectories
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path), compress=True)
    print(f'SAVED {blend_path} with {len(created)} animated promo cameras.', flush=True)

    # =========================================================================
    # Structured Blender Motion State Inspection (per blender-motion-state-inspection)
    # Re-open the saved file fresh so we inspect the persisted state!
    # =========================================================================
    bpy.ops.wm.open_mainfile(filepath=str(blend_path))
    S = bpy.context.scene
    col = bpy.data.collections[col_name]

    # Build BVH of scene terrain & buildings to check camera ground clearance / collisions
    v_all, f_all = [], []
    for o in S.objects:
        if o.type != 'MESH':
            continue
        if o.name.startswith('林坡') or o.name.startswith('场边') or o.name.startswith('林荫路') or o.name.startswith('山林'):
            continue
        off = len(v_all)
        M = o.matrix_world
        v_all.extend(M @ v.co for v in o.data.vertices)
        for p in o.data.polygons:
            vs = p.vertices
            for k in range(1, len(vs) - 1):
                f_all.append((off + vs[0], off + vs[k], off + vs[k + 1]))
    bvh_scene = BVHTree.FromPolygons(v_all, f_all)

    report = {
        'blend_file': str(blend_path),
        'scene_fps': S.render.fps,
        'resolution': [S.render.resolution_x, S.render.resolution_y],
        'frame_range': [S.frame_start, S.frame_end],
        'inventory': {
            'total_objects': len(S.objects),
            'static_cameras': sum(1 for o in S.objects if o.type == 'CAMERA' and o.name not in col.objects),
            'promo_cameras': sum(1 for o in col.objects if o.type == 'CAMERA'),
            'promo_targets': sum(1 for o in col.objects if o.type == 'EMPTY'),
            'promo_path_curves': sum(1 for o in col.objects if o.type == 'CURVE'),
        },
        'shots': [],
        'verdict': 'PASS',
        'issues': [],
    }

    for idx in range(1, 11):
        dur = seconds[idx]
        total_f = dur * FPS
        mode = 'weather' if idx == 1 else 'day'
        cam_ob = next(o for o in col.objects if o.type == 'CAMERA' and o.get('镜头编号') == idx)
        tgt_ob = next(o for o in col.objects if o.type == 'EMPTY' and o.name == f'目标 · {idx:02d} {names[idx]}')

        # Inspect EVERY single frame (1..total_f) for exact position, aim, roll, FOV, per-frame step smoothness, and ground clearance
        sample_frames = list(range(1, total_f + 1))
        max_pos_err_mm = 0.0
        max_aim_err_deg = 0.0
        max_roll_deg = 0.0
        max_fov_err_deg = 0.0
        max_step_deg = 0.0
        min_ground_clear = 999.0
        prev_fwd = None
        prev_f = None
        key_samples = []

        for f in sample_frames:
            S.frame_set(f)
            bpy.context.view_layer.update()
            t = (f - 1) / (total_f - 1)
            exp_eye, exp_aim, exp_fov, _, _ = shot(idx, t, mode)

            M_cam = cam_ob.matrix_world
            pos = M_cam.to_translation()
            fwd = (M_cam.to_3x3() @ Vector((0, 0, -1))).normalized()
            right = (M_cam.to_3x3() @ Vector((1, 0, 0))).normalized()
            up = (M_cam.to_3x3() @ Vector((0, 1, 0))).normalized()

            exp_pos = Vector(exp_eye)
            exp_fwd = (Vector(exp_aim) - exp_pos).normalized()

            pos_err_mm = (pos - exp_pos).length * 1000.0
            aim_err_deg = math.degrees(fwd.angle(exp_fwd))
            # World Z-up horizon levelness -> right vector's Z component should be ~0
            roll_deg = abs(math.degrees(math.asin(max(-1.0, min(1.0, right.z)))))
            fov_actual = math.degrees(cam_ob.data.angle_y)
            fov_err_deg = abs(fov_actual - float(exp_fov))

            if prev_fwd is not None and f == prev_f + 1:
                step_deg = math.degrees(fwd.angle(prev_fwd))
                max_step_deg = max(max_step_deg, step_deg)
            prev_fwd = fwd.copy()
            prev_f = f

            # Raycast straight down from camera to check clearance above ground/floor
            hit = bvh_scene.ray_cast(pos + Vector((0, 0, 0.05)), Vector((0, 0, -1)))
            clear = float(pos.z - hit[0].z) if hit[0] is not None else 99.0
            min_ground_clear = min(min_ground_clear, clear)

            max_pos_err_mm = max(max_pos_err_mm, pos_err_mm)
            max_aim_err_deg = max(max_aim_err_deg, aim_err_deg)
            max_roll_deg = max(max_roll_deg, roll_deg)
            max_fov_err_deg = max(max_fov_err_deg, fov_err_deg)

            if f in (1, total_f // 2, total_f):
                key_samples.append({
                    'frame': f,
                    'pos': [round(pos.x, 2), round(pos.y, 2), round(pos.z, 2)],
                    'fwd': [round(fwd.x, 3), round(fwd.y, 3), round(fwd.z, 3)],
                    'fov_y': round(fov_actual, 2),
                    'clearance_m': round(clear, 2),
                })

        # Also check scale drift (camera scale must stay (1,1,1))
        sc = cam_ob.scale
        scale_err = max(abs(sc.x - 1.0), abs(sc.y - 1.0), abs(sc.z - 1.0))

        ok = (
            max_pos_err_mm < 5.0
            and max_aim_err_deg < 0.25
            and max_roll_deg < 0.1
            and max_fov_err_deg < 0.1
            and max_step_deg < 5.0
            and scale_err < 0.001
            and min_ground_clear > 0.3
        )
        if not ok:
            report['verdict'] = 'FAIL'
            report['issues'].append(f'Shot {idx:02d} exceeded thresholds')

        entry = {
            'shot': idx,
            'name': f'{idx:02d}_{names[idx]}',
            'title': CN_TITLES[idx],
            'camera_object': cam_ob.name,
            'target_object': tgt_ob.name,
            'frames': total_f,
            'seconds': dur,
            'max_pos_err_mm': round(max_pos_err_mm, 3),
            'max_aim_err_deg': round(max_aim_err_deg, 4),
            'max_roll_deg': round(max_roll_deg, 4),
            'max_fov_err_deg': round(max_fov_err_deg, 4),
            'max_step_deg_per_frame': round(max_step_deg, 4),
            'min_ground_clearance_m': round(min_ground_clear, 2),
            'status': 'PASS' if ok else 'FAIL',
            'samples': key_samples,
        }
        report['shots'].append(entry)
        print(
            f"Shot {idx:02d} {names[idx]:8s} | {total_f:3d}f | pos_err={max_pos_err_mm:.3f}mm "
            f"| aim_err={max_aim_err_deg:.4f}deg | roll={max_roll_deg:.4f}deg "
            f"| fov_err={max_fov_err_deg:.4f}deg | min_clear={min_ground_clear:.2f}m | {entry['status']}",
            flush=True,
        )

    out_json = D / 'motion_inspection.json'
    out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
    print('VERDICT:', report['verdict'], '->', out_json, flush=True)


if __name__ == '__main__':
    main()
