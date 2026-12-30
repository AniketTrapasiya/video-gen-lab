---
name: publishing-checklist
description: Checklist and platform limits for publishing a finished video to YouTube, Instagram and Facebook (when to publish, titles, keywords, tags, scheduling, covers, loudness). Use before uploading or scheduling anything, or when writing titles, descriptions and tags.
---

# Publishing checklist

## Before anything

- Never publish or schedule unless the owner asked for it, for that video.
- Check the file: length, sound, no black or frozen parts, and frames at 0.0, 0.5, 1.0 and 2.0 s.
- Stories go out one at a time with gaps between them. Never post a batch at once.
- Account names, channel ids and page ids are private. They live in `AGENTS.local.md` and in the config
  folder, never in this repository.

## Title, description, tags

- The title states the rule or the question and holds the main search keyword (the person, place or
  thing). Under about 60 characters before hashtags.
- The first two lines of the description repeat three to five search phrases in plain sentences.
- The closing question of the video goes first in the description and the caption.
- Tags: exact search phrases first, then related topics. No filler such as "viral" or "trending".
- Never add tags or titles about a topic the video is not about. Misleading metadata breaks platform rules
  and can get a video removed.
- Write published text in the script the channel's audience searches in. On-screen captions inside the
  film are a separate choice.
- State what is legend and what is documented when the story is historical.

## Platform limits

- YouTube title: at most 100 UTF-16 characters; an emoji counts as two.
- YouTube tags: at most 500 characters, counting the quotes YouTube adds around multi-word tags. Stay under
  about 470.
- YouTube description: at most 15 hashtags; more can make YouTube ignore them all.
- To schedule on YouTube, upload as private with a `publishAt` time. New channels have a daily upload limit
  of about ten.
- The API thumbnail shows on watch pages and in search only. The cover in the Shorts feed is a frame
  YouTube picks, and it can be changed only in the YouTube mobile app. So frame 0 must be the cover.
- Instagram: up to 30 hashtags. The Instagram API cannot schedule; use the platform's own scheduler or a
  timed job that posts at the time. Reels can be scheduled at most about 29 days ahead.
- Scheduling tools often default to "share now". Choose the schedule option first.
- One email address is one Instagram account. Creating a second account with an email already in use can
  lock the first one.

## File

- Vertical 1080x1920 for anything meant for the Shorts or Reels feed.
- Loudness -14 LUFS (see `voice-and-score`). Instagram needs H.264 video with AAC sound.
- Never upload the same film twice.

## After

- Verify the upload through the API or the page: title, time, visibility.
- A job that must outlive the session is started with `systemd-run --user`, not left in a shell.
- Check retention after three days (see `shorts-rules`).
