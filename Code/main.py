"""
Master orchestrator for the M3 Gaussian Elimination video project.

Usage:
  python main.py                  # Full pipeline (verify -> audio -> render 1080p -> combine)
  python main.py --quality low    # Quick 480p15 preview build
  python main.py --render-only    # Skip audio regeneration and render/combine scenes
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
ROOT_DIR = CODE_DIR.parent
AUDIO_DIR = ROOT_DIR / "Assets" / "audio"
MEDIA_DIR = ROOT_DIR / "media"
FINAL_MP4 = ROOT_DIR / "Gaussian_Elimination_Video.mp4"

SCENES = [
    ("scene_1_hook.py", "Scene1Hook", "scene_1"),
    ("scene_2_concept.py", "Scene2Concept", "scene_2"),
    ("scene_3_visualisation.py", "Scene3Visualisation", "scene_3"),
    ("scene_4_worked_example.py", "Scene4WorkedExample", "scene_4"),
    ("scene_5_interpretation.py", "Scene5Interpretation", "scene_5"),
    ("scene_6_credits.py", "Scene6Credits", "scene_6"),
]

QUALITY_FLAGS = {
    "low": ("-ql", "480p15"),
    "medium": ("-qm", "720p30"),
    "high": ("-qh", "1080p60"),
}


def run_step(cmd, cwd=CODE_DIR):
    print(f">>> {' '.join(str(c) for c in cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def main():
    parser = argparse.ArgumentParser(description="Build M3 Gaussian Elimination Video")
    parser.add_argument("--quality", choices=["low", "medium", "high"], default="high")
    parser.add_argument("--render-only", action="store_true")
    args = parser.parse_args()

    py = sys.executable

    # 1. Numerical verification
    run_step([py, str(CODE_DIR / "math_verify.py")])

    # 2. Narration audio generation (if not skipped)
    if not args.render_only:
        run_step([py, str(CODE_DIR / "generate_audio.py")])

    q_flag, res_dir = QUALITY_FLAGS[args.quality]
    muxed_clips = []
    out_clips_dir = ROOT_DIR / "Assets" / "rendered_clips"
    out_clips_dir.mkdir(parents=True, exist_ok=True)

    # 3. Render each scene and mux with its narration track
    for script_name, cls_name, scene_key in SCENES:
        run_step(
            [
                py,
                "-m",
                "manim",
                q_flag,
                "--media_dir",
                str(MEDIA_DIR),
                str(CODE_DIR / script_name),
                cls_name,
            ]
        )

        stem = Path(script_name).stem
        raw_mp4 = MEDIA_DIR / "videos" / stem / res_dir / f"{cls_name}.mp4"
        if not raw_mp4.exists():
            raise FileNotFoundError(f"Expected rendered clip not found: {raw_mp4}")

        wav_path = AUDIO_DIR / f"{scene_key}.wav"
        muxed_mp4 = out_clips_dir / f"{scene_key}_muxed.mp4"

        if wav_path.exists():
            vid_dur = probe_duration(raw_mp4)
            aud_dur = probe_duration(wav_path)
            print(f"    {scene_key}: video={vid_dur:.2f}s, audio={aud_dur:.2f}s")
            # Ensure both streams align cleanly: pad shorter stream with freeze/silence
            if vid_dur < aud_dur:
                pad_sec = aud_dur - vid_dur + 0.15
                run_step(
                    [
                        "ffmpeg",
                        "-y",
                        "-i",
                        str(raw_mp4),
                        "-i",
                        str(wav_path),
                        "-filter_complex",
                        f"[0:v]tpad=stop_mode=clone:stop_duration={pad_sec:.3f}[v]",
                        "-map",
                        "[v]",
                        "-map",
                        "1:a",
                        "-c:v",
                        "libx264",
                        "-pix_fmt",
                        "yuv420p",
                        "-r",
                        "60" if args.quality == "high" else ("30" if args.quality == "medium" else "15"),
                        "-c:a",
                        "aac",
                        "-b:a",
                        "192k",
                        "-shortest",
                        str(muxed_mp4),
                    ]
                )
            else:
                run_step(
                    [
                        "ffmpeg",
                        "-y",
                        "-i",
                        str(raw_mp4),
                        "-i",
                        str(wav_path),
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
                        "-af",
                        "apad",
                        "-shortest",
                        str(muxed_mp4),
                    ]
                )
        else:
            run_step(["ffmpeg", "-y", "-i", str(raw_mp4), "-c", "copy", str(muxed_mp4)])

        muxed_clips.append(muxed_mp4)

    # 4. Concatenate all 6 scenes into Gaussian_Elimination_Video.mp4
    concat_file = out_clips_dir / "concat_list.txt"
    concat_file.write_text("\n".join(f"file '{p.resolve()}'" for p in muxed_clips))
    run_step(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_file),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "18",
            "-preset",
            "medium",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            str(FINAL_MP4),
        ]
    )

    final_dur = probe_duration(FINAL_MP4)
    print(f"\nDONE! Final video: {FINAL_MP4} ({final_dur:.2f}s / {final_dur / 60:.2f} min)")
    if final_dur > 420:
        raise RuntimeError(f"Video duration {final_dur:.2f}s exceeds 7-minute limit (420s)!")


if __name__ == "__main__":
    main()
