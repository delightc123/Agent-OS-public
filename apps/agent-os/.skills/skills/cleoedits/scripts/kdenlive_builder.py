#!/usr/bin/env python3
"""
kdenlive_builder.py — write an editable Kdenlive (24.02+ / 26.x) project.

Layout (bottom → top), the way Kdenlive shows it:
    A1  music / voice          (--music)
    V1  main footage / A-roll  (--aroll)
    V2  transparent overlay    (--overlay, e.g. a HyperFrames/Remotion .mov with alpha)

Media is referenced by ABSOLUTE path (Kdenlive never copies it), so keep the files where they are.

Examples
    # Vertical reel (Instagram/TikTok/Shorts)
    kdenlive_builder.py --aroll bg.mov --overlay caption.mov --music song.mp3 \
        --width 1080 --height 1920 --out pipeline/work/job/job.kdenlive

    # Landscape (default 1920x1080, 30 fps) — same flags as the original script
    kdenlive_builder.py --aroll a_roll.mp4 --out edit.kdenlive

    # Several V1 clips back to back: repeat --aroll, optionally with a frame range PATH@IN-OUT
    # (inclusive, timeline-fps frames). The same file can be used twice (e.g. camera / insert / camera);
    # Kdenlive keeps the unused footage as handles, so the creator can drag each cut point.
    kdenlive_builder.py --aroll cam.mov@0-143 --aroll screen.mov --aroll cam.mov@195-293 ...
"""

import argparse
import json
import os
import subprocess
import uuid

from lxml import etree

KDENLIVE_VERSION = "26.08.3"
MLT_VERSION = "7.43.0"


def probe(path: str) -> dict:
    res = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", path],
        capture_output=True, text=True, check=True,
    )
    return json.loads(res.stdout)


def frames_for(path: str, fps: float) -> int:
    dur = float(probe(path).get("format", {}).get("duration", 10.0))
    return max(1, int(round(dur * fps)))


def clip_type(path: str) -> int:
    """Kdenlive clip types: 0 = audio+video, 1 = audio only, 2 = video only."""
    kinds = {s.get("codec_type") for s in probe(path).get("streams", [])}
    if "video" in kinds and "audio" in kinds:
        return 0
    return 1 if "audio" in kinds else 2


def new_uuid() -> str:
    return "{" + str(uuid.uuid4()) + "}"


def prop(parent, name: str, value) -> None:
    etree.SubElement(parent, "property", name=name).text = str(value)


def parse_segment(spec: str):
    """'path' or 'path@IN-OUT' (inclusive frame range) -> (abs_path, in or None, out or None)."""
    if "@" in spec:
        path, rng = spec.rsplit("@", 1)
        a, b = rng.split("-")
        return os.path.abspath(path), int(a), int(b)
    return os.path.abspath(spec), None, None


def build(aroll, overlay, music, out_path, fps=30.0, width=1920, height=1080) -> None:
    out_abs = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_abs), exist_ok=True)
    fps_num = int(round(fps))
    if isinstance(aroll, str):
        aroll = [aroll]
    segments = [parse_segment(s) for s in aroll]

    # One bin clip per distinct file: (key, abs_path, kind, frames, kdenlive_id)
    clips = []
    next_id = 2
    sources = [(f"aroll{i}", p) for i, p in enumerate(dict.fromkeys(s[0] for s in segments))]
    sources += [("overlay", overlay and os.path.abspath(overlay)), ("music", music and os.path.abspath(music))]
    for key, p in sources:
        if p:
            clips.append((key, p, clip_type(p), frames_for(p, fps), next_id))
            next_id += 1
    seq_kid = next_id
    clip_by_path = {c[1]: c for c in clips if c[0].startswith("aroll")}

    # V1 entries back to back: (clip, in, out)
    v1 = []
    for path, a, b in segments:
        c = clip_by_path[path]
        a = 0 if a is None else a
        b = c[3] - 1 if b is None else min(b, c[3] - 1)
        if not 0 <= a <= b:
            raise SystemExit(f"bad frame range {a}-{b} for {path} ({c[3]} frames)")
        v1.append((c, a, b))

    # Timeline length = the footage (V1). Overlays/music are trimmed to it, so a 1-frame-longer
    # overlay render or MP3 padding can never make the export longer than the edit.
    total = sum(b - a + 1 for _, a, b in v1)
    out_f = total - 1

    mlt = etree.Element("mlt", LC_NUMERIC="C", producer="main_bin", version=MLT_VERSION,
                        root=os.path.dirname(out_abs))
    gcd = __import__("math").gcd(width, height)
    etree.SubElement(
        mlt, "profile",
        description=f"{width}x{height} {fps_num} fps", width=str(width), height=str(height),
        progressive="1", sample_aspect_num="1", sample_aspect_den="1",
        display_aspect_num=str(width // gcd), display_aspect_den=str(height // gcd),
        frame_rate_num=str(fps_num), frame_rate_den="1", colorspace="709",
    )

    def media_producer(pid, c, timeline_audio_only=False):
        key, path, ctype, frames, kid = c
        el = etree.SubElement(mlt, "chain", id=pid, out=str(frames - 1))
        prop(el, "length", frames)
        prop(el, "eof", "pause")
        prop(el, "resource", path)
        prop(el, "mlt_service", "avformat-novalidate")
        prop(el, "seekable", 1)
        prop(el, "kdenlive:clipname", os.path.basename(path))
        prop(el, "kdenlive:id", kid)
        prop(el, "kdenlive:clip_type", ctype)
        prop(el, "kdenlive:folderid", -1)
        if timeline_audio_only:
            prop(el, "set.test_audio", 0)
            prop(el, "set.test_image", 1)
        return el

    # Bin copies (what the Project Bin shows)
    bin_ids = {}
    for c in clips:
        bin_ids[c[0]] = f"bin_{c[0]}"
        media_producer(bin_ids[c[0]], c)

    # Black background track (Kdenlive always has one)
    black = etree.SubElement(mlt, "producer", id="black_track", out=str(out_f))
    prop(black, "length", total)
    prop(black, "eof", "continue")
    prop(black, "resource", "black")
    prop(black, "aspect_ratio", 1)
    prop(black, "mlt_service", "color")
    prop(black, "kdenlive:playlistid", "black_track")
    prop(black, "mlt_image_format", "rgba")
    prop(black, "set.test_audio", 0)

    track_tractors = []  # (tractor_id, is_audio)

    def add_track(idx, name, is_audio, clip, entries=None):
        """entries: [(clip, in, out)] placed back to back; default = `clip` from frame 0, cut to the timeline."""
        if entries is None:
            entries = [(clip, 0, min(clip[3], total) - 1)] if clip is not None else []
        # MLT XML resolves references in document order: define each clip BEFORE the playlist using it.
        # One timeline chain per entry (what Kdenlive itself writes), all sharing the bin clip's kdenlive:id.
        tl_ids = []
        for n, (c, _, _) in enumerate(entries):
            tl_id = f"tl_{c[0]}" if len(entries) == 1 else f"tl_{c[0]}_{n}"
            media_producer(tl_id, c, timeline_audio_only=is_audio)
            tl_ids.append(tl_id)
        pl_a = etree.SubElement(mlt, "playlist", id=f"playlist{idx}a")
        pl_b = etree.SubElement(mlt, "playlist", id=f"playlist{idx}b")
        if is_audio:
            prop(pl_a, "kdenlive:audio_track", 1)
            prop(pl_b, "kdenlive:audio_track", 1)
        for tl_id, (_, a, b) in zip(tl_ids, entries):
            etree.SubElement(pl_a, "entry", producer=tl_id, **{"in": str(a), "out": str(b)})
        clip = entries[0][0] if entries else None
        tr = etree.SubElement(mlt, "tractor", id=f"track{idx}", out=str(out_f))
        if is_audio:
            prop(tr, "kdenlive:audio_track", 1)
        prop(tr, "kdenlive:track_name", name)
        prop(tr, "kdenlive:trackheight", 69)
        prop(tr, "kdenlive:timeline_active", 1)
        prop(tr, "kdenlive:collapsed", 0)
        prop(tr, "kdenlive:thumbs_format", "")
        prop(tr, "kdenlive:audio_rec", "")
        hide = ({"hide": "video"} if is_audio
                else {"hide": "audio"} if entries and all(e[0][2] == 2 for e in entries) else {})
        etree.SubElement(tr, "track", producer=pl_a.get("id"), **hide)
        etree.SubElement(tr, "track", producer=pl_b.get("id"), **hide)
        track_tractors.append((tr.get("id"), is_audio))

    by_key = {c[0]: c for c in clips}
    idx = 1
    # Audio tracks first (Kdenlive order), then video bottom→top
    add_track(idx, "Music", True, by_key.get("music")); idx += 1
    add_track(idx, "Footage", False, None, entries=v1); idx += 1
    add_track(idx, "Overlay", False, by_key.get("overlay")); idx += 1

    seq_uuid = new_uuid()
    seq = etree.SubElement(mlt, "tractor", id=seq_uuid, out=str(out_f))
    prop(seq, "kdenlive:uuid", seq_uuid)
    prop(seq, "kdenlive:clipname", "Sequence 1")
    prop(seq, "kdenlive:sequenceproperties.hasAudio", 1)
    prop(seq, "kdenlive:sequenceproperties.hasVideo", 1)
    prop(seq, "kdenlive:sequenceproperties.activeTrack", 2)
    prop(seq, "kdenlive:sequenceproperties.tracksCount", len(track_tractors))
    prop(seq, "kdenlive:sequenceproperties.zoom", 8)
    prop(seq, "kdenlive:sequenceproperties.verticalzoom", 1)
    prop(seq, "kdenlive:sequenceproperties.position", 0)
    prop(seq, "kdenlive:sequenceproperties.scrollPos", 0)
    prop(seq, "kdenlive:sequenceproperties.disablepreview", 0)
    prop(seq, "kdenlive:sequenceproperties.documentuuid", seq_uuid)
    prop(seq, "kdenlive:sequenceproperties.groups", "[]")
    prop(seq, "kdenlive:sequenceproperties.guides", "[]")
    prop(seq, "kdenlive:duration", f"{total}")
    prop(seq, "kdenlive:maxduration", total)
    prop(seq, "kdenlive:producer_type", 17)
    prop(seq, "kdenlive:id", seq_kid)
    prop(seq, "kdenlive:clip_type", 0)
    prop(seq, "kdenlive:folderid", -1)
    etree.SubElement(seq, "track", producer="black_track")
    for tid, _ in track_tractors:
        etree.SubElement(seq, "track", producer=tid)
    # Internal compositing / mixing, exactly what Kdenlive adds itself
    for i, (_, is_audio) in enumerate(track_tractors, start=1):
        tr = etree.SubElement(seq, "transition", id=f"transition{i}")
        prop(tr, "a_track", 0)
        prop(tr, "b_track", i)
        prop(tr, "internal_added", 237)
        prop(tr, "always_active", 1)
        if is_audio:
            prop(tr, "mlt_service", "mix")
            prop(tr, "kdenlive_id", "mix")
            prop(tr, "sum", 1)
        else:
            prop(tr, "mlt_service", "qtblend")
            prop(tr, "kdenlive_id", "qtblend")
            prop(tr, "compositing", 0)
            prop(tr, "distort", 0)
            prop(tr, "rotate_center", 0)

    main_bin = etree.SubElement(mlt, "playlist", id="main_bin")
    prop(main_bin, "kdenlive:folder.-1.2", "")
    prop(main_bin, "kdenlive:docproperties.version", "1.1")
    prop(main_bin, "kdenlive:docproperties.kdenliveversion", KDENLIVE_VERSION)
    prop(main_bin, "kdenlive:docproperties.uuid", new_uuid())
    prop(main_bin, "kdenlive:docproperties.opensequences", seq_uuid)
    prop(main_bin, "kdenlive:docproperties.activetimeline", seq_uuid)
    prop(main_bin, "kdenlive:docproperties.audioChannels", 2)
    prop(main_bin, "kdenlive:docproperties.enableproxy", 0)
    prop(main_bin, "kdenlive:docproperties.seekOffset", 30000)
    prop(main_bin, "kdenlive:docproperties.projectfolder", os.path.dirname(out_abs))
    prop(main_bin, "kdenlive:docproperties.rendercategory", "")
    prop(main_bin, "kdenlive:docproperties.renderurl",
         os.path.join(os.path.dirname(out_abs), os.path.splitext(os.path.basename(out_abs))[0] + ".mp4"))
    prop(main_bin, "xml_retain", 1)
    etree.SubElement(main_bin, "entry", producer=seq_uuid, **{"in": "0", "out": str(out_f)})
    for c in clips:
        etree.SubElement(main_bin, "entry", producer=bin_ids[c[0]], **{"in": "0", "out": str(c[3] - 1)})

    project = etree.SubElement(mlt, "tractor", id="tractor_project", out=str(out_f))
    prop(project, "kdenlive:projectTractor", 1)
    etree.SubElement(project, "track", producer=seq_uuid, **{"in": "0", "out": str(out_f)})

    etree.ElementTree(mlt).write(out_abs, pretty_print=True, xml_declaration=True, encoding="UTF-8")
    print(f"[OK] Kdenlive project written to: {out_abs}")


def main():
    ap = argparse.ArgumentParser(description="Build an editable .kdenlive project (Kdenlive 24.02+)")
    ap.add_argument("--aroll", required=True, action="append",
                    help="Main footage (V1). Repeat to place clips back to back; PATH@IN-OUT uses frames IN..OUT")
    ap.add_argument("--overlay", default=None, help="Transparent overlay .mov/.webm (V2)")
    ap.add_argument("--music", default=None, help="Music / voice track (A1), trimmed to the footage length")
    ap.add_argument("--out", required=True, help="Output .kdenlive path")
    ap.add_argument("--fps", type=float, default=30.0, help="Timeline fps (default 30)")
    ap.add_argument("--width", type=int, default=1920, help="Canvas width (1080 for vertical reels)")
    ap.add_argument("--height", type=int, default=1080, help="Canvas height (1920 for vertical reels)")
    a = ap.parse_args()
    build(a.aroll, a.overlay, a.music, a.out, a.fps, a.width, a.height)


if __name__ == "__main__":
    main()
