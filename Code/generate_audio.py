"""
Generate English narration audio for all 6 scenes and output exact segment
timestamps (Assets/audio/timings.json) so Manim animations stay synchronized.

Primary TTS: edge-tts (natural neural voice)
Fallback TTS: macOS `say`
"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

from narration_data import NARRATION_SEGMENTS

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "Assets" / "audio"
TMP_DIR = ROOT / "Assets" / "audio_tmp"

# Inter-segment breathing pauses (seconds)
PAUSE_AFTER = {
    "s1_03": 0.9,
    "s1_05": 0.8,
    "s2_02": 0.6,
    "s2_04": 0.6,
    "s2_05": 0.8,
    "s3_02": 0.6,
    "s3_03": 0.6,
    "s3_04": 0.6,
    "s3_05": 0.8,
    "s4_01": 0.6,
    "s4_03": 0.6,
    "s4_04": 0.8,
    "s4_06": 0.6,
    "s4_07": 0.9,
    "s4_08": 0.5,
    "s4_09": 0.5,
    "s4_10": 1.0,
    "s5_02": 0.7,
    "s5_04": 0.8,
    "s6_02": 0.7,
    "s6_03": 1.2,
}
DEFAULT_PAUSE = 0.45


def get_duration(path: Path) -> float:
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


def make_silence(duration: float, out_wav: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=44100:cl=mono",
            "-t",
            f"{duration:.3f}",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


async def synth_edge_tts(text: str, out_mp3: Path, voice: str = "en-US-BrianNeural", rate: str = "+6%"):
    import edge_tts

    communicate = edge_tts.Communicate(text, voice=voice, rate=rate)
    await communicate.save(str(out_mp3))


def synth_say(text: str, out_wav: Path, voice: str = "Daniel"):
    aiff_path = out_wav.with_suffix(".aiff")
    subprocess.run(["say", "-v", voice, "-r", "168", "-o", str(aiff_path), text], check=True)
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(aiff_path), "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", str(out_wav)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    aiff_path.unlink(missing_ok=True)


async def build_all():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    TMP_DIR.mkdir(parents=True, exist_ok=True)

    use_edge = True
    try:
        import edge_tts  # noqa: F401
    except ImportError:
        use_edge = False

    timings = {}
    total_duration = 0.0

    for scene_key, segments in NARRATION_SEGMENTS.items():
        scene_parts = []
        scene_timings = []
        cursor = 0.0

        for seg in segments:
            seg_id = seg["id"]
            seg_wav = TMP_DIR / f"{seg_id}.wav"

            if use_edge:
                seg_mp3 = TMP_DIR / f"{seg_id}.mp3"
                try:
                    await synth_edge_tts(seg["text"], seg_mp3)
                    subprocess.run(
                        [
                            "ffmpeg",
                            "-y",
                            "-i",
                            str(seg_mp3),
                            "-ar",
                            "44100",
                            "-ac",
                            "1",
                            "-c:a",
                            "pcm_s16le",
                            str(seg_wav),
                        ],
                        check=True,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                except Exception as exc:
                    print(f"[warn] edge-tts failed on {seg_id} ({exc}); falling back to macOS say")
                    use_edge = False
                    synth_say(seg["text"], seg_wav)
            else:
                synth_say(seg["text"], seg_wav)

            speech_dur = get_duration(seg_wav)
            pause_dur = PAUSE_AFTER.get(seg_id, DEFAULT_PAUSE)
            silence_wav = TMP_DIR / f"{seg_id}_sil.wav"
            make_silence(pause_dur, silence_wav)

            scene_parts.append(seg_wav)
            scene_parts.append(silence_wav)

            slot_dur = speech_dur + pause_dur
            scene_timings.append(
                {
                    "id": seg_id,
                    "text": seg["text"],
                    "start": round(cursor, 3),
                    "speech_duration": round(speech_dur, 3),
                    "pause": round(pause_dur, 3),
                    "slot_duration": round(slot_dur, 3),
                    "end": round(cursor + slot_dur, 3),
                }
            )
            cursor += slot_dur

        concat_txt = TMP_DIR / f"{scene_key}_concat.txt"
        concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in scene_parts))

        scene_wav = AUDIO_DIR / f"{scene_key}.wav"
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
                "-c:a",
                "pcm_s16le",
                str(scene_wav),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        exact_scene_dur = get_duration(scene_wav)
        timings[scene_key] = {
            "audio_file": str(scene_wav.relative_to(ROOT)),
            "duration": round(exact_scene_dur, 3),
            "segments": scene_timings,
        }
        total_duration += exact_scene_dur
        print(f"{scene_key}: {exact_scene_dur:.2f}s ({len(segments)} segments)")

    timings["_total_duration"] = round(total_duration, 3)
    timings["_tts_engine"] = "edge-tts (en-US-BrianNeural)" if use_edge else "macOS say (Daniel)"

    timings_path = AUDIO_DIR / "timings.json"
    timings_path.write_text(json.dumps(timings, indent=2))
    print(f"Total narration duration: {total_duration:.2f}s ({total_duration / 60:.2f} min)")
    print(f"Saved timings to {timings_path}")


if __name__ == "__main__":
    asyncio.run(build_all())
