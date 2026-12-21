# Comment replies: runbook

Read by the scheduled session that answers viewer comments on the channel. The owner asked for
these replies to be posted without asking each time. Everything else (deleting, hiding, editing
videos) still needs the owner.

1. Read comments with Windsor `get_data` (connector `youtube`, the WONDERLOOPBOX account), fields
   `comment_id, comment_video_id, comment_text, comment_published_at, comment_reply_count`,
   date range: the last 7 days.
2. Skip any comment whose id is already in `ops/replied_comments.txt` (one id per line).
3. Skip spam, links, self-promotion, hate, sexual content, anything asking for personal info, and
   comments from the channel itself. Do not reply to them; note how many were skipped.
4. Reply with `youtube_reply_to_comment` in the commenter's language. 1–2 short sentences, warm,
   specific to what they said and to that video's story, no links, no requests for subs every
   time (at most 1 reply in 5 may invite them to the next story). Answer the story question if
   they answered it ("I'd forgive them too 🥹"). Never claim to be a person, never share
   personal details, never argue.
5. At most 30 replies per run. Append replied ids to `ops/replied_comments.txt`, commit, push to
   `main`.
6. Finish with a short Korean summary for the owner: how many replied/skipped, and any comment
   that needs the owner (complaints, collaboration requests, copyright claims).
