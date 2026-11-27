"""
Replaces the AI-generated narration with Kanishq's original human voice recordings
in Assets/my_voiceover/scene_1.m4a .. scene_6.m4a without modifying any Manim
animations, AI backups, or original video files.

Exports:
  Gaussian_Elimination_Final_My_Voice.mp4 (1920x1080, 16:9, 60 FPS, H.264 + AAC)
"""

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOICE_DIR = ROOT / "Assets" / "my_voiceover"
OUT_WORK = ROOT / "Assets" / "my_voiceover_clips"
MEDIA_DIR = ROOT / "media" / "videos"
FINAL_OUT = ROOT / "Gaussian_Elimination_Final_My_Voice.mp4"

SCENES = [
    ("scene_1", MEDIA_DIR / "scene_1_hook" / "1080p60" / "Scene1Hook.mp4"),
    ("scene_2", MEDIA_DIR / "scene_2_concept" / "1080p60" / "Scene2Concept.mp4"),
    ("scene_3", MEDIA_DIR / "scene_3_visualisation" / "1080p60" / "Scene3Visualisation.mp4"),
    ("scene_4", MEDIA_DIR / "scene_4_worked_example" / "1080p60" / "Scene4WorkedExample.mp4"),
    ("scene_5", MEDIA_DIR / "scene_5_interpretation" / "1080p60" / "Scene5Interpretation.mp4"),
    ("scene_6", MEDIA_DIR / "scene_6_credits" / "1080p60" / "Scene6Credits.mp4"),
]

TARGET_I = -15.5
TARGET_TP = -1.5
TARGET_LRA = 7.0


def ffprobe_json(path: Path) -> dict:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_format",
            "-show_streams",
            "-of",
            "json",
            str(path),
        ],
        text=True,
    )
    return json.loads(out)


def get_duration(path: Path) -> float:
    return float(ffprobe_json(path)["format"]["duration"])


def normalize_voiceover(src_m4a: Path, out_wav: Path) -> dict:
    """
    Consistent, transparent two-pass linear loudness normalization.
    Preserves exact speaking speed, pitch, and natural vocal dynamics.
    """
    pass1 = subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src_m4a),
            "-af",
            f"highpass=f=70,loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    matches = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", pass1.stderr, re.DOTALL)
    if not matches:
        raise RuntimeError(f"Could not parse loudnorm stats for {src_m4a}:\n{pass1.stderr}")
    stats = json.loads(matches[-1])

    af_pass2 = (
        f"highpass=f=70,"
        f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:"
        f"measured_I={stats['input_i']}:"
        f"measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:"
        f"measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:"
        f"linear=true,"
        f"aresample=48000"
    )
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src_m4a),
            "-af",
            af_pass2,
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return stats


def extend_scene1_video(src_mp4: Path, out_mp4: Path, hold_seconds: float, split_time: float = 35.10):
    """
    Extend Scene 1 cleanly by inserting a brief hold at split_time (right before the
    0.5s fade-out of the title card) so the full narration plays with zero cutoff.
    """
    filter_complex = (
        f"[0:v]split=2[v1][v2];"
        f"[v1]trim=start=0:end={split_time:.3f},setpts=PTS-STARTPTS,"
        f"tpad=stop_mode=clone:stop_duration={hold_seconds:.3f}[pre];"
        f"[v2]trim=start={split_time:.3f},setpts=PTS-STARTPTS[post];"
        f"[pre][post]concat=n=2:v=1:a=0,fps=60[vout]"
    )
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src_mp4),
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "16",
            "-preset",
            "medium",
            "-r",
            "60",
            str(out_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main():
    OUT_WORK.mkdir(parents=True, exist_ok=True)
    report = {"scenes": [], "final_video": str(FINAL_OUT)}

    muxed_clips = []
    timeline_cursor = 0.0

    for scene_key, raw_mp4 in SCENES:
        if not raw_mp4.exists():
            raise FileNotFoundError(f"Missing original Manim render: {raw_mp4}")

        m4a_path = VOICE_DIR / f"{scene_key}.m4a"
        if not m4a_path.exists():
            raise FileNotFoundError(f"Missing voice recording: {m4a_path}")

        norm_wav = OUT_WORK / f"{scene_key}_norm.wav"
        stats = normalize_voiceover(m4a_path, norm_wav)

        raw_vid_dur = get_duration(raw_mp4)
        aud_dur = get_duration(norm_wav)

        vid_for_mux = raw_mp4
        hold_added = 0.0

        if aud_dur > raw_vid_dur:
            # Scene 1 voice is slightly longer than its animation -> add brief hold before fadeout
            hold_added = round((aud_dur - raw_vid_dur) + 0.25, 3)
            extended_mp4 = OUT_WORK / f"{scene_key}_extended.mp4"
            extend_scene1_video(raw_mp4, extended_mp4, hold_seconds=hold_added, split_time=35.10)
            vid_for_mux = extended_mp4

        vid_dur = get_duration(vid_for_mux)
        trailing_silence = max(0.0, vid_dur - aud_dur)

        muxed_mp4 = OUT_WORK / f"{scene_key}_human_muxed.mp4"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(vid_for_mux),
                "-i",
                str(norm_wav),
                "-map",
                "0:v",
                "-map",
                "1:a",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                "48000",
                "-ac",
                "2",
                "-af",
                "apad",
                "-t",
                f"{vid_dur:.6f}",
                str(muxed_mp4),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        muxed_dur = get_duration(muxed_mp4)
        muxed_clips.append(muxed_mp4)

        # Measure output clip loudness to verify audio presence
        ebur = subprocess.run(
            ["ffmpeg", "-hide_banner", "-nostats", "-i", str(muxed_mp4), "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
            capture_output=True,
            text=True,
            check=True,
        )
        out_i_match = re.findall(r"I:\s+([-\d.]+)\s+LUFS", ebur.stderr)
        out_i = float(out_i_match[-1]) if out_i_match else None

        scene_info = {
            "scene": scene_key,
            "voice_file": str(m4a_path.relative_to(ROOT)),
            "raw_video_duration_s": round(raw_vid_dur, 3),
            "voice_duration_s": round(aud_dur, 3),
            "hold_added_s": hold_added,
            "final_scene_duration_s": round(muxed_dur, 3),
            "trailing_silence_s": round(trailing_silence, 3),
            "timeline_start_s": round(timeline_cursor, 3),
            "timeline_end_s": round(timeline_cursor + muxed_dur, 3),
            "input_loudness_lufs": float(stats["input_i"]),
            "normalized_loudness_lufs": out_i,
        }
        report["scenes"].append(scene_info)
        timeline_cursor += muxed_dur
        print(
            f"[{scene_key}] raw_vid={raw_vid_dur:.2f}s | voice={aud_dur:.2f}s | "
            f"hold={hold_added:.2f}s | final={muxed_dur:.2f}s | LUFS {stats['input_i']} -> {out_i}"
        )

    concat_txt = OUT_WORK / "concat_human.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in muxed_clips))

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_txt),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-r",
            "60",
            "-crf",
            "18",
            "-preset",
            "medium",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-movflags",
            "+faststart",
            str(FINAL_OUT),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    final_probe = ffprobe_json(FINAL_OUT)
    v_stream = next(s for s in final_probe["streams"] if s["codec_type"] == "video")
    a_stream = next(s for s in final_probe["streams"] if s["codec_type"] == "audio")
    final_dur = float(final_probe["format"]["duration"])

    report["final_specs"] = {
        "duration_s": round(final_dur, 3),
        "duration_min": round(final_dur / 60.0, 2),
        "under_7_min_limit": final_dur <= 420.0,
        "width": v_stream["width"],
        "height": v_stream["height"],
        "aspect_ratio": v_stream.get("display_aspect_ratio", "16:9"),
        "fps": v_stream["r_frame_rate"],
        "video_codec": v_stream["codec_name"],
        "pix_fmt": v_stream["pix_fmt"],
        "audio_codec": a_stream["codec_name"],
        "audio_sample_rate": int(a_stream["sample_rate"]),
        "audio_channels": int(a_stream["channels"]),
        "file_size_mb": round(FINAL_OUT.stat().st_size / (1024 * 1024), 2),
    }

    report_path = OUT_WORK / "voiceover_sync_report.json"
    report_path.write_text(json.dumps(report, indent=2))
    print("\nFINAL VIDEO VERIFIED:")
    print(json.dumps(report["final_specs"], indent=2))


if __name__ == "__main__":
    main()
