"""
유튜브 링크 -> 오디오 파일(wav) 추출 스크립트

사용법:
    python extract_audio.py "https://www.youtube.com/watch?v=..."

필요 패키지:
    pip install yt-dlp
    (+ ffmpeg가 시스템에 설치되어 있어야 함)
"""

import sys
import shutil
import argparse
from pathlib import Path

import yt_dlp


def check_dependencies() -> None:
    """
    ffmpeg, deno가 시스템에 설치되어 있는지 확인한다.
    없으면 설치 방법을 안내하고 프로그램을 종료한다.

    이 두 도구는 pip로 설치되지 않는 시스템 레벨 프로그램이라
    requirements.txt만으로는 자동 설치가 불가능함.
    - ffmpeg: 오디오 인코딩/변환에 필요
    - deno: yt-dlp가 유튜브의 JS 챌린지를 풀기 위해 필요 (2026년부터 사실상 필수)
    """
    missing = []

    if shutil.which("ffmpeg") is None:
        missing.append(
            (
                "ffmpeg",
                {
                    "Windows": "winget install ffmpeg",
                    "macOS": "brew install ffmpeg",
                    "Linux": "sudo apt install ffmpeg",
                },
            )
        )

    if shutil.which("deno") is None:
        missing.append(
            (
                "deno",
                {
                    "Windows": "winget install DenoLand.Deno",
                    "macOS": "brew install deno",
                    "Linux": "curl -fsSL https://deno.land/install.sh | sh",
                },
            )
        )

    if missing:
        print("[오류] 다음 프로그램이 설치되어 있지 않습니다:\n", file=sys.stderr)
        for name, install_cmds in missing:
            print(f"  - {name}", file=sys.stderr)
            for os_name, cmd in install_cmds.items():
                print(f"      {os_name}: {cmd}", file=sys.stderr)
        print(
            "\n설치 후 새 터미널(cmd)을 열고 다시 실행해주세요.", file=sys.stderr
        )
        sys.exit(1)


def extract_audio(youtube_url: str, output_dir: str = "audio_output") -> str:
    """
    유튜브 링크에서 오디오를 추출해 wav 파일로 저장한다.

    Args:
        youtube_url: 유튜브 영상 URL
        output_dir: 결과 파일을 저장할 디렉토리

    Returns:
        저장된 오디오 파일의 경로 (str)
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # yt-dlp 옵션: 오디오만 추출 + wav로 변환
    # wav를 쓰는 이유: 이후 단계(음원 분리, MIDI 변환)에서 대부분
    # 비압축 포맷을 요구하거나 품질 손실을 피할 수 있어서
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "192",
            }
        ],
        # 진행 상황을 콘솔에 표시
        "quiet": False,
        "no_warnings": False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(youtube_url, download=True)
        title = info.get("title", "unknown")
        output_path = f"{output_dir}/{title}.wav"

    print(f"[완료] 오디오 추출 완료: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="유튜브 링크에서 오디오 추출")
    parser.add_argument("url", help="유튜브 영상 URL")
    parser.add_argument(
        "-o", "--output", default="audio_output", help="출력 디렉토리 (기본: audio_output)"
    )
    args = parser.parse_args()

    check_dependencies()

    try:
        extract_audio(args.url, args.output)
    except Exception as e:
        print(f"[오류] 오디오 추출 실패: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
