# kokoro-tts-cli

Simple CLI for generating speech locally with Kokoro ONNX. Supports single, multiple and blended voices with optional MP3 output.

## acknowledgment

This project is built on top of [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx)

They provide the core tooling that make local text-to-speech possible. This repo is just a lightweight CLI wrapper around their work.

## requirements

- python 3.12+
- [uv](https://github.com/astral-sh/uv)
- [ffmpeg](https://github.com/ffmpeg/ffmpeg) (optional, for converting to mp3)

## setup

```sh
git clone https://github.com/your-username/kokoro-tts-cli.git
cd kokoro-tts-cli
uv sync
```

## download model files to directory

```sh
curl -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

## usage

```sh
uv run main.py <command> [options]
```

## commands

```sh
# single voice
uv run main.py single --voice af_bella --text "hello world"

# multiple voices
uv run main.py multiple --voices af_bella,af_sky --text "hello world"

# blend 2 voices
uv run main.py blend --voices af_alloy,af_sky --text "hello world"
```

## flag options

**required**

- `--text`
- `--voice` (single)
- `--voices` (multiple, blend)

**optional**

- `--output` \<file.wav\> (default: auto-generated)
- `--speed` \<float\> (default: 1.3)
- `--lang` \<code\> (default: en-us)
- `--mp3` (also generate .mp3)
- `--ratio` \<float\> (_blend only_, default: 50)

## output format

```sh
<timestamp>_<mode>_<voices>.wav
```

```sh
1714493021_single_af_bella.wav
1714493025_multiple_af_bella-af_sky.wav
1714493030_blend_af_alloy-af_sky.wav
```
