"""
Posting client for Bluesky.
Credentials come from environment variables (GitHub Secrets).

Required env vars:
  BSKY_HANDLE       — e.g. yourhandle.bsky.social
  BSKY_APP_PASSWORD — from Bluesky Settings → App Passwords
"""

import os
from atproto import Client as BskyClient, models


def publish(post_text: str, reply_text: str | None):
    """Publishes to Bluesky; a dialogue's reply goes in as a thread reply.

    Errors are not caught: a failed post should fail the workflow run and
    keep the quote out of the posted history.
    """
    client = BskyClient()
    client.login(os.environ["BSKY_HANDLE"], os.environ["BSKY_APP_PASSWORD"])
    post = client.send_post(text=post_text)
    if reply_text:
        # send_post wants a ReplyRef (root + parent), not the raw response.
        ref = models.create_strong_ref(post)
        client.send_post(
            text=reply_text,
            reply_to=models.AppBskyFeedPost.ReplyRef(root=ref, parent=ref),
        )
    print("Bluesky: posted")
