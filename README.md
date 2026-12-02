# Podcast Transcriber

Transcribe a podcast into chapters. A topic line starts a chapter and the following lines belong to it.

People look this up as `podcast transcription github` when they want source code they can run, read, and change.

## Features

- A topic line starts with Topic.
- Later lines join that chapter.
- Chapters keep their order.
- A file with no topic is rejected.

## Quick start

```bash
python podcast_transcriber.py
python test_podcast_transcriber.py
```

## Example

```python
from podcast_transcriber import chapters
print(chapters(["Topic: Intro", "Welcome"])[0]["title"])
```

## How it fits together

Pass the transcript lines. chapters() is the show notes outline.

## Limits

Audio decoding stays in your recorder or Whisper. This is the chapter step.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
