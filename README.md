# givemesheet (incomplete)

유튜브 링크를 넣으면 피아노 악보(초안)를 자동으로 생성해주는 오픈소스 도구입니다.

## 파이프라인

1. **오디오 추출** — 유튜브 링크에서 오디오(wav)를 추출
2. 음원 분리 — 피아노 소리만 분리 (예정)
3. MIDI 변환 — 오디오를 음표(MIDI)로 변환 (예정)
4. 악보 렌더링 — MIDI를 오선보 이미지/PDF로 변환 (예정)

## 필수 설치

Python 패키지 외에, 시스템에 아래 두 프로그램이 별도로 설치되어 있어야 합니다.

| 프로그램 | 용도 | 설치 명령어 |
|---|---|---|
| ffmpeg | 오디오 인코딩/변환 | Windows: `winget install ffmpeg`<br>macOS: `brew install ffmpeg`<br>Linux: `sudo apt install ffmpeg` |
| deno | yt-dlp가 유튜브 JS 챌린지를 풀기 위해 필요 | Windows: `winget install DenoLand.Deno`<br>macOS: `brew install deno`<br>Linux: `curl -fsSL https://deno.land/install.sh \| sh` |

설치 후 **새 터미널을 열어야** PATH가 반영됩니다.

## 설치 및 실행

```bash
# 1. 저장소 클론
git clone https://github.com/<your-username>/yt2piano.git
cd yt2piano

# 2. Python 패키지 설치
pip install -r requirements.txt

# 3. (위 표의 ffmpeg, deno 설치 확인)

# 4. 실행
python extract_audio.py "https://www.youtube.com/watch?v=영상ID"
```

실행하면 `audio_output/` 폴더에 wav 파일이 생성됩니다.

## 현재 진행 상황

- [x] 1단계: 오디오 추출 (yt-dlp)
- [ ] 2단계: 음원 분리
- [ ] 3단계: MIDI 변환
- [ ] 4단계: 악보 렌더링

## 라이선스

MIT
