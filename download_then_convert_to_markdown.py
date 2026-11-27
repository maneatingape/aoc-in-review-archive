#!/usr/bin/env python3
"""Recreate an archived Reddit thread as a Markdown page, from the Arctic Shift archive.

Fetches a post and every archived comment from the Arctic Shift API
(https://arctic-shift.photon-reddit.com), works out the original Reddit URL and the
Arctic Shift archive URL, and writes a Markdown file laid out like the Reddit thread
page: title, flair, post body or media, vote bar, then the
nested comment tree (replies are nested blockquotes, which render as thread lines).

Only the Python standard library is used (Python 3.9+).

Example:
    python3 download_then_convert_to_markdown.py t3_1vxqwqc    # writes "<post title>.md"
"""
from __future__ import annotations

import argparse
import html
import http.client
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

API_BASE = "https://arctic-shift.photon-reddit.com/api"
ARCHIVE_SEARCH = "https://arctic-shift.photon-reddit.com/search?fun=ids&ids="
REDDIT = "https://www.reddit.com"
USER_AGENT = "reddit-archive-to-md/1.0 (python-urllib)"
TREE_LIMIT = 25000          # maximum the comments/tree endpoint accepts
IDS_BATCH = 500             # maximum ids per /ids request

Json = Dict[str, Any]


def log(msg: str) -> None:
    print(msg, file=sys.stderr)


# --------------------------------------------------------------------------------------
# Arctic Shift API
# --------------------------------------------------------------------------------------

class ApiError(RuntimeError):
    pass


def api_get(endpoint: str, params: Dict[str, Any], retries: int = 5) -> Any:
    """GET an Arctic Shift endpoint and return its `data` field, retrying politely."""
    url = f"{API_BASE}/{endpoint}?{urllib.parse.urlencode(params)}"
    delay = 2.0
    for attempt in range(retries + 1):
        last = attempt == retries
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if (e.code == 429 or e.code >= 500) and not last:
                reset = e.headers.get("X-RateLimit-Reset")
                try:
                    wait = float(reset) + 1 if reset else delay
                except ValueError:
                    wait = delay
                log(f"  HTTP {e.code} from Arctic Shift, retrying in {wait:.0f}s ...")
                time.sleep(min(wait, 300))
                delay *= 2
                continue
            detail = e.read()[:300].decode("utf-8", "replace")
            raise ApiError(f"HTTP {e.code} for {url}: {detail}") from None
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError,
                http.client.HTTPException, json.JSONDecodeError) as e:
            if last:
                raise ApiError(f"Request failed for {url}: {e}") from None
            log(f"  {type(e).__name__}: {e}; retrying in {delay:.0f}s ...")
            time.sleep(delay)
            delay *= 2
            continue

        if isinstance(payload, dict) and payload.get("error"):
            err = str(payload["error"])
            if "timeout" in err.lower() and not last:
                log(f"  Arctic Shift timed out, retrying in {delay:.0f}s ...")
                time.sleep(delay)
                delay *= 2
                continue
            raise ApiError(f"Arctic Shift error for {url}: {err}")
        return payload.get("data") if isinstance(payload, dict) else payload
    raise ApiError(f"Giving up on {url}")


def fetch_post(post_id: str) -> Json:
    data = api_get("posts/ids", {"ids": post_id})
    if not data:
        raise ApiError(f"Post t3_{post_id} was not found in the Arctic Shift archive")
    return data[0]


def fetch_comments(post_id: str) -> Dict[str, Json]:
    """Return every archived comment of a post, keyed by comment id (no 'replies' field).

    The tree endpoint returns the whole thread for anything below TREE_LIMIT comments.
    Bigger threads come back with Reddit-style "more" stubs, which are expanded by
    fetching the stub's parent subtree and, failing that, the listed ids directly.
    """
    link_id = f"t3_{post_id}"
    comments: Dict[str, Json] = {}
    more: List[Json] = []

    def ingest(nodes: Optional[List[Json]]) -> None:
        for node in nodes or []:
            kind, data = node.get("kind"), node.get("data") or {}
            if kind == "t1" and data.get("id"):
                replies = data.get("replies")
                comments[data["id"]] = {k: v for k, v in data.items() if k != "replies"}
                if isinstance(replies, dict):
                    ingest((replies.get("data") or {}).get("children"))
            elif kind == "more":
                more.append(data)

    ingest(api_get("comments/tree", {"link_id": link_id, "limit": TREE_LIMIT}))

    expanded = set()
    for _ in range(10000):
        if not more:
            break
        stub = more.pop()
        wanted = stub.get("children") or []
        missing = [c for c in wanted if c not in comments]
        parent = stub.get("parent_id") or link_id
        if wanted and not missing:
            continue
        if parent.startswith("t1_") and parent not in expanded:
            expanded.add(parent)
            ingest(api_get("comments/tree", {"link_id": link_id, "parent_id": parent, "limit": TREE_LIMIT}))
            missing = [c for c in missing if c not in comments]
        for i in range(0, len(missing), IDS_BATCH):
            batch = api_get("comments/ids", {"ids": ",".join(missing[i:i + IDS_BATCH])}) or []
            ingest([{"kind": "t1", "data": c} for c in batch])
    return comments


# --------------------------------------------------------------------------------------
# Input parsing
# --------------------------------------------------------------------------------------

POST_ID_RE = re.compile(r"^(?:t3_)?([a-z0-9]{2,13})$", re.I)


def parse_post_id(arg: str) -> str:
    """Turn a post id ("t3_1vxqwqc", or "1vxqwqc" without the prefix) into its bare form."""
    m = POST_ID_RE.match(arg.strip())
    if not m:
        raise ValueError(f"Not a Reddit post id: {arg!r} (expected something like t3_1vxqwqc)")
    return m.group(1).lower()


# --------------------------------------------------------------------------------------
# Reddit markdown -> portable (GitHub-flavoured) markdown
# --------------------------------------------------------------------------------------

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
CODE_SPAN_RE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
ANGLE_LINK_RE = re.compile(r"<(?:https?|mailto):[^<>\s]+>", re.I)
MEDIA_RE = re.compile(r'!\[(img|gif|video)\]\(([^)\s]+)(?:\s+"((?:[^"\\]|\\.)*)")?\)')
LINK_RE = re.compile(r'\[((?:[^\[\]\\]|\\.)*)\]\((<[^<>\n]*>|[^()\s]*(?:\([^()\s]*\)[^()\s]*)*)(\s+"[^"]*")?\)')
BARE_URL_RE = re.compile(r"\bhttps?://[^\s<>\x00]+", re.I)
SPOILER_RE = re.compile(r">!(.+?)!<")
HTML_LIKE_RE = re.compile(r"<(?=[A-Za-z/!?])")
SUP_PAREN_RE = re.compile(r"(?<!\\)\^\(([^()\n]*)\)")
SUP_WORD_RE = re.compile(r"(?<!\\)\^([^\s^]+)")
SUB_USER_RE = re.compile(r"(?<![\w/\\-])/?\b(r|u)/([A-Za-z0-9_-]{2,21})(?![\w-])")
IMAGE_URL_RE = re.compile(
    r"https?://(?:preview\.redd\.it|i\.redd\.it|i\.imgur\.com|external-preview\.redd\.it)/"
    r"\S+?\.(?:png|jpe?g|gif|webp)(?:\?\S*)?", re.I)
PLACEHOLDER_RE = re.compile(r"\x00(\d+)\x00")
SPOILER_OPEN = "&#8203;<details><summary>Spoiler</summary>"   # zero-width lead keeps it inline
SPOILER_CLOSE = "</details>"


def media_url(meta: Optional[Json]) -> Optional[str]:
    """Best direct URL for an entry of Reddit's media_metadata."""
    if not isinstance(meta, dict):
        return None
    s = meta.get("s") or {}
    url = s.get("gif") or s.get("u") or s.get("mp4")
    if not url and meta.get("p"):
        url = meta["p"][-1].get("u")
    return html.unescape(url) if url else None


class Ctx:
    """What the body converter needs to know about the thing being rendered."""

    def __init__(self, post_id: str, media_metadata: Optional[Json] = None):
        self.post_id = post_id
        self.media = media_metadata if isinstance(media_metadata, dict) else {}


def render_media_ref(kind: str, ref: str, caption: Optional[str], ctx: Ctx) -> str:
    """Render Reddit's inline media syntax: ![img](id), ![gif](giphy|id), ![img](emote|...)."""
    meta = ctx.media.get(ref)
    alt = (caption or kind).replace("]", "")
    if ref.startswith("emote|"):
        url = media_url(meta)
        name = ref.split("|")[-1]
        return f'<img src="{url}" alt=":{name}:" height="20">' if url else f":{name}:"
    if ref.startswith("giphy|"):
        url = media_url(meta) or f"https://media.giphy.com/media/{ref.split('|')[1]}/giphy.gif"
        return f"![{alt}]({url})"
    if ref.lower().startswith("http"):
        return f"![{alt}]({ref})"
    if isinstance(meta, dict) and meta.get("e") == "RedditVideo":
        return f"[▶ Video]({REDDIT}/link/{ctx.post_id}/video/{ref}/player)"
    url = media_url(meta)
    return f"![{alt}]({url})" if url else f"*[{kind} not archived: {ref}]*"


def _inline_basic(text: str, put: Callable[[str], str]) -> str:
    """Spoilers, superscript and raw-HTML neutralising (Reddit never renders raw HTML)."""
    text = SPOILER_RE.sub(lambda m: put(SPOILER_OPEN) + m.group(1) + put(SPOILER_CLOSE), text)
    text = HTML_LIKE_RE.sub("&lt;", text)
    text = SUP_PAREN_RE.sub(lambda m: put("<sup>") + m.group(1) + put("</sup>"), text)
    text = SUP_WORD_RE.sub(lambda m: put("<sup>") + m.group(1) + put("</sup>"), text)
    return text


def _autolink_sub_user(m: re.Match) -> str:
    kind, name = m.group(1), m.group(2)
    url = f"{REDDIT}/r/{name}/" if kind == "r" else f"{REDDIT}/user/{name}/"
    return f"[{m.group(0).replace('_', chr(92) + '_')}]({url})"


def transform_line(line: str, ctx: Ctx) -> str:
    stripped = line.strip()
    if IMAGE_URL_RE.fullmatch(stripped):          # a lone image link renders as the image
        return line.replace(stripped, f"![image]({stripped})")

    stash: List[str] = []

    def put(s: str) -> str:
        stash.append(s)
        return f"\x00{len(stash) - 1}\x00"

    line = CODE_SPAN_RE.sub(lambda m: put(m.group(0)), line)
    line = ANGLE_LINK_RE.sub(lambda m: put(m.group(0)), line)
    line = MEDIA_RE.sub(lambda m: put(render_media_ref(m.group(1), m.group(2), m.group(3), ctx)), line)
    line = LINK_RE.sub(
        lambda m: put("[" + _inline_basic(m.group(1), put) + "](" + m.group(2) + (m.group(3) or "") + ")"), line)
    line = BARE_URL_RE.sub(lambda m: put(m.group(0)), line)
    line = _inline_basic(line, put)
    line = SUB_USER_RE.sub(_autolink_sub_user, line)
    for _ in range(10):                           # stashed text can itself hold placeholders
        if "\x00" not in line:
            break
        line = PLACEHOLDER_RE.sub(lambda m: stash[int(m.group(1))], line)
    return line


LEADING_WS_RE = re.compile(r"^[ \t ]+")


def normalize_nbsp_indent(line: str) -> str:
    """Reddit's rich-text editor indents code with non-breaking spaces ("\\xa0 \\xa0 code")
    and pads empty lines with them; turn those into real spaces / blank lines so the code
    still renders as a code block."""
    m = LEADING_WS_RE.match(line)
    if not m or " " not in m.group(0):
        return line
    if m.end() == len(line):
        return ""
    return m.group(0).replace(" ", " ") + line[m.end():]


def convert_body(text: Optional[str], ctx: Ctx) -> str:
    """Convert a Reddit markdown body so it renders the same way in ordinary Markdown viewers.

    Code (fenced or indented) is left untouched; an unclosed fence is closed so it cannot
    swallow the rest of the page.
    """
    if not text:
        return ""
    text = text.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n")
    out: List[str] = []
    fence: Optional[Tuple[str, int]] = None
    for line in text.split("\n"):
        if not fence:
            line = normalize_nbsp_indent(line)
        if fence:
            out.append(line)
            m = FENCE_RE.match(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and not m.group(2).strip():
                fence = None
            continue
        m = FENCE_RE.match(line)
        if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence = (m.group(1)[0], len(m.group(1)))
            out.append(line)
            continue
        if line.startswith(("    ", "\t")):       # indented code (or list continuation): verbatim
            out.append(line)
            continue
        out.append(transform_line(line, ctx))
    if fence:
        out.append(fence[0] * fence[1])
    return "\n".join(out).strip("\n")


# --------------------------------------------------------------------------------------
# Small formatting helpers
# --------------------------------------------------------------------------------------

MD_SPECIAL_RE = re.compile(r"([\\`*_\[\]<>|~])")


def md_escape(s: str) -> str:
    s = MD_SPECIAL_RE.sub(r"\\\1", s)
    return re.sub(r"^([#>+-])", r"\\\1", s)   # would start a heading/quote/list at line start


def heading_text(s: str) -> str:
    """Escape a title for use after '# ' (a trailing run of #'s would be eaten as a closer)."""
    return re.sub(r"(\s)(#+)\s*$", lambda m: m.group(1) + "\\#" * len(m.group(2)), md_escape(s))


def chip(s: str) -> str:
    """Inline code span used as a badge (flair, OP, MOD ...)."""
    s = s.strip()
    ticks = "``" if "`" in s else "`"
    pad = " " if ticks == "``" else ""
    return f"{ticks}{pad}{s}{pad}{ticks}"


def fmt_time(ts: Any) -> str:
    try:
        dt = datetime.fromtimestamp(float(ts), timezone.utc)
    except (TypeError, ValueError, OverflowError, OSError):
        return "unknown date"
    return f"{dt:%b} {dt.day}, {dt.year}, {dt:%H:%M} UTC"


def fmt_score(n: Any) -> str:
    try:
        n = int(n)
    except (TypeError, ValueError):
        return "•"
    if abs(n) >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


def flair(text: Optional[str], richtext: Optional[List[Json]]) -> str:
    """Render user/post flair; custom flair emojis become small inline images."""
    if richtext:
        parts, has_emoji = [], False
        for part in richtext:
            if part.get("e") == "emoji" and part.get("u"):
                has_emoji = True
                parts.append(f'<img src="{html.unescape(part["u"])}" alt="{html.escape(part.get("a", ""))}" height="16">')
            elif part.get("e") == "text":
                parts.append(html.unescape(part.get("t", "")))
        if has_emoji:
            joined = "".join(p if p.startswith("<img") else md_escape(p) for p in parts).strip()
            return joined
        text = "".join(parts)
    text = html.unescape(text or "").strip()
    return chip(text) if text else ""


def user_link(name: Optional[str]) -> str:
    if not name or name == "[deleted]":
        return "**[deleted]**"
    return f"**[u/{md_escape(name)}]({REDDIT}/user/{urllib.parse.quote(name)}/)**"


def reddit_url_for(post: Json) -> str:
    link = post.get("permalink") or f"/comments/{post['id']}/"
    return link if link.startswith("http") else REDDIT + link


def archive_url_for(fullname: str) -> str:
    return ARCHIVE_SEARCH + fullname


# --------------------------------------------------------------------------------------
# Comment tree
# --------------------------------------------------------------------------------------

def top_sort_key(c: Json) -> Tuple[int, int, float]:
    """Reddit's "top" order: pinned comments first, then highest score, then oldest."""
    try:
        score = int(c.get("score") or 0)
    except (TypeError, ValueError):
        score = 0
    try:
        created = float(c.get("created_utc") or 0)
    except (TypeError, ValueError):
        created = 0.0
    return (0 if c.get("stickied") else 1, -score, created)


def build_tree(comments: Dict[str, Json], post_id: str) -> Tuple[List[Json], Dict[str, List[Json]]]:
    """Return (top-level comments, children-by-parent-fullname), sorted by top.

    Comments whose parent is missing from the archive hang under a placeholder, much like
    Reddit shows a "[deleted]" parent.
    """
    link_id = f"t3_{post_id}"
    children: Dict[str, List[Json]] = defaultdict(list)
    for c in comments.values():
        children[c.get("parent_id") or link_id].append(c)

    roots = list(children.get(link_id, []))
    for parent, kids in list(children.items()):
        if parent == link_id or (parent.startswith("t1_") and parent[3:] in comments):
            continue
        roots.append({
            "id": parent.split("_", 1)[-1],
            "_placeholder": True,
            "author": None,
            "body": "",
            "score": None,
            "created_utc": min((k.get("created_utc") or 0) for k in kids),
        })

    roots.sort(key=top_sort_key)
    for kids in children.values():
        kids.sort(key=top_sort_key)
    return roots, children


def quote(lines: List[str]) -> List[str]:
    return [("> " + line) if line else ">" for line in lines]


def comment_lines(c: Json, children: Dict[str, List[Json]], post: Json, ctx_post_id: str) -> List[str]:
    """One comment (header, body, vote/link footer) followed by its replies, nested."""
    if c.get("_placeholder"):
        header = "**[comment not archived]**"
        body = "*This comment is missing from the archive; its replies are shown below.*"
        footer = ""
    else:
        badges = []
        if c.get("is_submitter") or (c.get("author") and c.get("author") == post.get("author")
                                     and c.get("author") != "[deleted]"):
            badges.append(chip("OP"))
        if c.get("distinguished") == "moderator":
            badges.append(chip("MOD"))
        elif c.get("distinguished") == "admin":
            badges.append(chip("ADMIN"))
        f = flair(c.get("author_flair_text"), c.get("author_flair_richtext"))
        if f:
            badges.append(f)
        meta = [fmt_time(c.get("created_utc"))]
        if c.get("edited"):
            meta.append(f"edited {fmt_time(c['edited'])}" if not isinstance(c["edited"], bool) else "edited")
        if c.get("stickied"):
            meta.insert(0, "📌 Pinned")
        if c.get("locked"):
            meta.append("🔒 Locked")
        header = " ".join([user_link(c.get("author"))] + badges) + " · " + " · ".join(meta)

        raw = c.get("body") or ""
        if raw.strip() in ("[removed]", "[deleted]"):
            body = f"*{raw.strip()}*"
        else:
            body = convert_body(raw, Ctx(ctx_post_id, c.get("media_metadata"))) or "*[empty]*"

        score = "–" if c.get("score_hidden") else fmt_score(c.get("score"))
        permalink = c.get("permalink") or f"/comments/{ctx_post_id}/_/{c['id']}/"
        permalink = permalink if permalink.startswith("http") else REDDIT + permalink
        footer = (f"<sub>⇧ **{score}** ⇩ · [permalink]({permalink})"
                  f" · [archive]({archive_url_for('t1_' + c['id'])})</sub>")

    lines = [header, ""] + body.split("\n")
    if footer:
        lines += ["", footer]
    for child in children.get(f"t1_{c['id']}", []):
        lines.append("")
        lines.extend(quote(comment_lines(child, children, post, ctx_post_id)))
    return lines


# --------------------------------------------------------------------------------------
# Post
# --------------------------------------------------------------------------------------

def preview_image(post: Json) -> Optional[str]:
    try:
        return html.unescape(post["preview"]["images"][0]["source"]["url"])
    except (KeyError, IndexError, TypeError):
        thumb = post.get("thumbnail")
        return thumb if isinstance(thumb, str) and thumb.startswith("http") else None


def post_media_lines(post: Json) -> List[str]:
    """Media/link portion of a post: crosspost banner, gallery, image, video, link, poll."""
    lines: List[str] = []
    source = post
    parents = post.get("crosspost_parent_list") or []
    if parents:
        source = parents[0]
        title = md_escape(html.unescape(source.get("title", "")))
        lines += [f"> 🔁 Crossposted from **r/{source.get('subreddit', '?')}** by "
                  f"{user_link(source.get('author'))}: [{title}]({reddit_url_for(source)})", ""]

    url = html.unescape(source.get("url_overridden_by_dest") or source.get("url") or "")
    mm = source.get("media_metadata") if isinstance(source.get("media_metadata"), dict) else {}
    gallery = (source.get("gallery_data") or {}).get("items") or []
    video = ((source.get("secure_media") or source.get("media") or {}) or {}).get("reddit_video") or {}

    if gallery:
        for i, item in enumerate(gallery, 1):
            meta = mm.get(item.get("media_id")) or {}
            img = media_url(meta)
            caption = (item.get("caption") or "").strip()
            alt = md_escape(caption) if caption else f"Image {i} of {len(gallery)}"
            status = f" (status: {meta['status']})" if meta.get("status") not in (None, "valid") else ""
            lines.append(f"![{alt}]({img})" if img else f"*[gallery image {i} of {len(gallery)} not archived{status}]*")
            if caption:
                lines.append(f"<sub>{md_escape(caption)}</sub>")
            if item.get("outbound_url"):
                lines.append(f"<sub>🔗 {item['outbound_url']}</sub>")
            lines.append("")
    elif source.get("is_video") or video:
        target = html.unescape(video.get("fallback_url") or url)
        thumb = preview_image(source)
        lines += [f"[![▶ Play video]({thumb})]({target})" if thumb else f"[▶ Play video]({target})",
                  "", f"<sub>▶ [{target}]({target})</sub>", ""]
    elif source.get("post_hint") == "image" or IMAGE_URL_RE.fullmatch(url or ""):
        lines += [f"![{md_escape(html.unescape(source.get('title', 'image')))}]({url})", ""]
    elif url and not source.get("is_self"):
        domain = source.get("domain") or urllib.parse.urlparse(url).netloc
        thumb = preview_image(source)
        if thumb:
            lines += [f"[![{md_escape(domain)}]({thumb})]({url})", ""]
        lines += [f"🔗 **[{md_escape(domain)}]({url})** ↗", ""]

    poll = source.get("poll_data")
    if isinstance(poll, dict) and poll.get("options"):
        total = poll.get("total_vote_count")
        lines.append(f"**📊 Poll** · {total} votes" if total is not None else "**📊 Poll**")
        lines.append("")
        for opt in poll["options"]:
            votes = opt.get("vote_count")
            lines.append(f"- {md_escape(opt.get('text', ''))}" + (f" — **{votes}**" if votes is not None else ""))
        lines.append("")

    if source is not post and source.get("selftext"):
        lines += quote(convert_body(source.get("selftext"), Ctx(source.get("id", ""), mm)).split("\n")) + [""]
    return lines


def render_markdown(post: Json, comments: Dict[str, Json]) -> str:
    post_id = post["id"]
    reddit_url = reddit_url_for(post)
    archive_url = archive_url_for(f"t3_{post_id}")
    title = html.unescape(post.get("title") or "(untitled)")
    roots, children = build_tree(comments, post_id)

    out: List[str] = [f"# {heading_text(title)}", ""]

    tags = []
    link_flair = flair(post.get("link_flair_text"), post.get("link_flair_richtext"))
    if link_flair:
        tags.append(link_flair)
    for flag, label in (("over_18", "NSFW"), ("spoiler", "Spoiler"), ("is_original_content", "OC")):
        if post.get(flag):
            tags.append(chip(label))
    if post.get("stickied") or post.get("pinned"):
        tags.append("📌 Pinned")
    if post.get("locked"):
        tags.append("🔒 Locked")
    if post.get("removed_by_category"):
        tags.append(chip(f"removed ({post['removed_by_category']})"))
    if tags:
        out += [" ".join(tags), ""]

    out += post_media_lines(post)
    selftext = (post.get("selftext") or "").strip()
    if selftext in ("[removed]", "[deleted]"):
        out += [f"*{selftext}*", ""]
    elif selftext:
        out += [convert_body(selftext, Ctx(post_id, post.get("media_metadata"))), ""]

    votes = f"⇧ **{fmt_score(post.get('score'))}** ⇩"
    if post.get("upvote_ratio") is not None:
        votes += f" ({round(float(post['upvote_ratio']) * 100)}% upvoted)"
    num = post.get("num_comments")
    out += [f"{votes} · 💬 **{num if num is not None else len(comments)}** comments", ""]
    out += [f"- 🔗 **Original:** <{reddit_url}>", f"- 🗄️ **Archive:** <{archive_url}>", ""]

    # Comments
    count_note = f"{len(comments)} archived"
    if num is not None and num != len(comments):
        count_note += f"; Reddit counted {num}"
    out += ["---", "", f"**💬 Comments** ({count_note}) · Sort by: **Top**", ""]
    if not roots:
        out += ["*No comments archived.*", ""]
    for i, c in enumerate(roots):
        out += ["---", ""]
        out += comment_lines(c, children, post, post_id) + [""]

    text = "\n".join(line.rstrip() if not line.endswith("  ") else line for line in out)
    text = text.replace("\xa0", " ")    # no non-breaking spaces anywhere, code blocks included
    return re.sub(r"\n{3,}", "\n\n", text).rstrip() + "\n"


# --------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------

FILENAME_MAX_BYTES = 252    # 255-byte name limit, less room for the ".md" suffix


def default_filename(post: Json) -> str:
    """The post's title plus ".md", e.g. "[2022 Day 25] In Review (Full of Hot Air).md".

    Only what a file name cannot hold is changed: "/" and control characters become "_",
    runs of whitespace become one space, and leading/trailing dots and spaces are dropped
    (a leading dot would hide the file). Falls back to the post id if nothing is left.
    """
    title = html.unescape(post.get("title") or "")
    name = re.sub(r"[/\x00-\x1f\x7f]", "_", title)
    name = " ".join(name.split()).strip(" .")
    name = name.encode("utf-8")[:FILENAME_MAX_BYTES].decode("utf-8", "ignore").rstrip(" .")
    return (name or post["id"]) + ".md"


def archive_one(post_id: str, args: argparse.Namespace) -> Tuple[str, str, str]:
    log(f"Fetching post t3_{post_id} ...")
    post = fetch_post(post_id)
    log(f"  {html.unescape(post.get('title', ''))!r} in r/{post.get('subreddit')}")
    log("Fetching comments ...")
    comments = fetch_comments(post_id)
    log(f"  {len(comments)} comments archived (Reddit reported {post.get('num_comments')})")

    markdown = render_markdown(post, comments)

    reddit_url, archive_url = reddit_url_for(post), archive_url_for(f"t3_{post_id}")
    path = Path(args.outdir) / default_filename(post)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(markdown, encoding="utf-8")
    return str(path), reddit_url, archive_url


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        description="Recreate an archived Reddit thread (post + all comments) as Markdown via Arctic Shift.")
    ap.add_argument("post_id", help="Reddit post id, e.g. t3_1vxqwqc")
    ap.add_argument("-d", "--outdir", default=".",
                    help="directory for the output file, which is named after the post's title (default: .)")
    args = ap.parse_args(argv)

    try:
        post_id = parse_post_id(args.post_id)
    except ValueError as e:
        ap.error(str(e))

    try:
        dest, reddit_url, archive_url = archive_one(post_id, args)
    except ApiError as e:
        log(f"ERROR: {e}")
        return 1
    print(f"Markdown:   {dest}\nReddit URL: {reddit_url}\nArchive:    {archive_url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
