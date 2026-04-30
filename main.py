import argparse
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
from pathlib import Path
import time
import subprocess


OUT_DIR = Path("output")


def get_kokoro():
    return Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")


def ts():
    return str(int(time.time()))


def make_name(mode, voices):
    v = voices.replace(",", "-")
    return f"{ts()}_{mode}_{v}.wav"


def ensure_out():
    OUT_DIR.mkdir(exist_ok=True)


def to_mp3(wav_path):
    mp3_path = wav_path.with_suffix(".mp3")
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_path), str(mp3_path)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def generate(kokoro, text, voice, path, speed, lang, mp3):
    samples, sr = kokoro.create(
        text,
        voice=voice,
        speed=speed,
        lang=lang,
    )
    sf.write(path, samples, sr)
    print(f"Created {path}")
    if mp3:
        to_mp3(path)


def cmd_single(args):
    k = get_kokoro()
    ensure_out()
    name = args.output or make_name("single", args.voice)
    path = OUT_DIR / name
    generate(k, args.text, args.voice, path, args.speed, args.lang, args.mp3)


def cmd_multiple(args):
    k = get_kokoro()
    ensure_out()
    for v in args.voices.split(","):
        name = args.output or make_name("multiple", v)
        path = OUT_DIR / name
        generate(k, args.text, v, path, args.speed, args.lang, args.mp3)


def cmd_blend(args):
    k = get_kokoro()
    ensure_out()

    v1, v2 = args.voices.split(",")
    r = args.ratio

    s1 = k.get_voice_style(v1)
    s2 = k.get_voice_style(v2)
    blend = np.add(s1 * (r / 100), s2 * ((100 - r) / 100))

    name = args.output or make_name("blend", args.voices)
    path = OUT_DIR / name

    generate(k, args.text, blend, path, args.speed, args.lang, args.mp3)


p = argparse.ArgumentParser()
sub = p.add_subparsers(required=True)

common = argparse.ArgumentParser(add_help=False)
common.add_argument("--text", required=True)
common.add_argument("--output")
common.add_argument("--speed", type=float, default=1.3)
common.add_argument("--lang", default="en-us")
common.add_argument("--mp3", action="store_true")

s1 = sub.add_parser("single", parents=[common])
s1.add_argument("--voice", required=True)
s1.set_defaults(func=cmd_single)

s2 = sub.add_parser("multiple", parents=[common])
s2.add_argument("--voices", required=True)
s2.set_defaults(func=cmd_multiple)

s3 = sub.add_parser("blend", parents=[common])
s3.add_argument("--voices", required=True)
s3.add_argument("--ratio", type=float, default=50)
s3.set_defaults(func=cmd_blend)

args = p.parse_args()
args.func(args)
