---
name: meeting-recording-extract
description: Turns a meeting screen recording into a timestamped transcript, the key shared screens, and a short digest. Use when the user points at a recording and wants to know what was said and what was shown.
---

# Meeting recording to digest

Needs `ffmpeg`, a local speech-to-text tool, Python with Pillow, and a way to read images.
The output is one digested note in the project's notes folder, never a raw dump.

## Steps

1. **Locate.**
   List the user's recordings newest first and confirm the length with `ffprobe`.
   A meeting split over several files is normal: process each part separately and state each part's length.
2. **Extract audio.**
   `ffmpeg -i <video> -vn -ac 1 -ar 16000 audio.wav`
3. **Check the audio is not silent.**
   `ffmpeg -i audio.wav -af volumedetect -f null -`
   A mean near -30 dB is speech. A mean near -91 dB is silence, so extract again from the source.
4. **Extract frames at scene changes.**
   `ffmpeg -i <video> -vf "select='gt(scene,0.3)',scale=1280:-2" -fps_mode vfr -frames:v 80 -q:v 3 f_%03d.jpg`
5. **Transcribe in chunks.**
   Split the audio into 5-minute pieces, transcribe each one, save it as soon as it is done, and add the chunk's start time to its timestamps.
   One long pass can end with no output and no error.
   Write a text file with `[MM:SS] text` lines.
6. **Remove duplicate frames.**
   Shrink each frame to 16x16 greyscale, mark each pixel as above or below the mean, and count the differing bits.
   Keep a frame only if it differs from every frame already kept.
   Start near 6 bits for screen shares, because most of the picture stays the same.
7. **Read the frames.**
   Put them on contact sheets of three and ask narrow questions, such as "read the visible text".
   Ask for the chat panel, participant list and meeting title by name, or they get skipped.
8. **Write the digest.**
   Cover decisions, facts, open questions and action items with timestamps.
   Where the recording contradicts existing notes, trust the recording and say what changed.

## Privacy

- Keep the audio, frames and transcript in a temporary folder outside the repo.
- If the meeting shows real customer or personal data, save nothing to the repo unless the user names a private location.
- Prefer local transcription and image reading. Ask before sending a recording to an outside service.
- Ignore the user's other windows if they appear in the recording.

## Pitfalls

- Newer ffmpeg versions removed `-vsync`. Use `-fps_mode`.
- On Windows, pass native paths (`C:/...`) to ffmpeg and Python, not shell-only paths such as `/tmp`.
- If reading a sheet times out, retry once with a shorter question.
