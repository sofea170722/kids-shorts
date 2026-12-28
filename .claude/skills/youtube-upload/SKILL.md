---
name: youtube-upload
description: Upload finished videos to YouTube (EngineeringGeeks4U or KidsStories4u) with thumbnail, title, description, hashtags and tags, schedule them, and write TikTok and Instagram captions. Use when the owner sends a video and asks to upload, post or schedule it.
---

# Upload a finished video to YouTube

For KidsStories4u, RUNBOOK.md wins wherever it differs (made for kids, 9 am release, approval before upload).

| Channel | Composio account | Channel id | Made for kids |
|---|---|---|---|
| EngineeringGeeks4U | `youtube_candle-alme` (default) | UCJBiQIovKBKx52gRfWJdR7g | false |
| KidsStories4u | `youtube_news-wese` | UCzF6q8PcKRiz9KDM4EiaNlg | true |

Not clear which channel is meant? Ask. Name the account in every Composio YouTube call.

## Steps
1. **Watch the video.** Contact sheets with ffmpeg (`fps=1/3,scale=480:-1,tile=4x5`) and a strip of the burned-in captions (`fps=1.5,crop=iw:ih*0.16:0:ih*0.62,scale=380:-1,tile=5x18`) give the whole script; no speech-to-text needed. Every claim in the text must come from the video.
2. **Check the channel.** COMPOSIO_SEARCH_TOOLS for the session id, then YOUTUBE_LIST_CHANNEL_VIDEOS (`mine: true`) and YOUTUBE_GET_VIDEO_DETAILS_BATCH with `status`: look for a duplicate, copy the current style, and note scheduled times (`publishAt`).
3. **Thumbnail.** `python3 .claude/skills/youtube-upload/thumb.py video.mp4 out.jpg --t 53.2 --top "HOW TO BUILD A" --main "ROBOT VACUUM" --badge "FROM A FAN ON WHEELS"`. Pick a frame of the finished object with NO burned-in caption (they fall between two captions, often only 0.1 s long, so tile that stretch frame by frame). Look at the result: no words over the object or the watermark. Must be under 2 MB.
4. **Texts**, saved in `engineeringgeeks4u/captions.md` (create it if missing; copy the pattern of the latest videos on the channel):
   - Title: `How to Build a ... <2 emoji> #Shorts`, under 100 characters.
   - Description: the problem in 1-2 lines, "So let's fix that, one problem at a time.", one emoji line per part, "What should we build next? Tell us in the comments 👇", then 5 hashtags that describe the video.
   - Tags: 9-12 search phrases. Category 27 (Education).
   - TikTok caption (short hook, a question, about 5 hashtags) and Instagram caption (a little longer, about 8 hashtags). The owner posts these by hand.
5. **Get the files to Composio.** Commit video and thumbnail to the session's branch and push. In COMPOSIO_REMOTE_WORKBENCH, download them from `https://raw.githubusercontent.com/sofea170722/kids-shorts/<commit>/...`, compare the sha256, then `upload_local_file(path)` gives the `s3key`. The repository is public, so the video can be seen there before release: say so.
6. **Upload as private** with YOUTUBE_MULTIPART_UPLOAD_VIDEO (videoFile = name, mimetype video/mp4, s3key). Check that the answer shows the right channelId. After an error, list the uploads before one retry, so nothing is uploaded twice.
7. **Set the thumbnail** with YOUTUBE_UPDATE_THUMBNAIL (raw GitHub URL).
8. **Release time.** If the owner gave none, offer the next free 8 pm Malaysia time slot (12:00 UTC) and wait for the answer. Never make a video public without a clear yes.
9. **Schedule.** The Composio update tool has no `publishAt`. For EngineeringGeeks4U use the workbench: `proxy_execute("PUT", "https://www.googleapis.com/youtube/v3/videos", "youtube", query_params={"part":"status"}, body={"id":ID,"status":{"privacyStatus":"private","publishAt":"2026-12-30T12:00:00Z","selfDeclaredMadeForKids":False,"embeddable":True,"license":"youtube","publicStatsViewable":True}})`. proxy_execute always uses the default account, so first GET `channels?part=id&mine=true` and check the id. For KidsStories4u use the Zapier way in RUNBOOK.md step 8.
10. **Read it back** (`status`, `snippet`, `contentDetails`): processed, right channel, right `publishAt`, made for kids as in the table, `hasCustomThumbnail` true.
11. Send the owner the video, thumbnail and captions, with the links and release times.
