#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 luigip7
"""Cuts an OpenStreetMap extract into small tiles with the roads, places, turn restrictions, trails and water that HillScout needs.

    make_tiles.py EXTRACT.osm.pbf AREA.poly NAME OUT_FOLDER

It writes OUT_FOLDER/NAME.bin (the tiles one after the other) and OUT_FOLDER/NAME.json (where each one is). Every part of a tile is a gzip
file of its own, with the same elements that the app would get from an Overpass server, so one partial request is enough to read it.
Only the tiles wholly inside the area of the extract are written: one at the border would lack roads without anybody noticing.
It needs osmium-tool (command "osmium") and the Python packages osmium, numpy and shapely."""
import collections, gzip, json, os, re, shutil, subprocess, sys, tempfile, time
import numpy as np
import osmium
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.prepared import prep

LAT, LON = 1_000_000, 1_500_000            # sides of a tile, 0.1 x 0.15 degrees, in the 1e-7 degrees OpenStreetMap uses
PARTS = ("roads", "places", "restrictions", "trails", "water", "points")

# ---- what is wanted. The coarse filter is run by osmium on the whole extract; the exact one, below, on what is left.
ALP = "Malga|Casera|Alpe|Alm|Alp|Baita|Maiensäss|Mayen"
COARSE = ["w/highway", "nwr/natural=peak,saddle,volcano,water,coastline,cave_entrance,arch,gorge,rock,stone,spring,hot_spring,geyser,tree",
    "n/mountain_pass", "nwr/tourism=alpine_hut,wilderness_hut,viewpoint,attraction,museum,zoo", "nwr/amenity=shelter,place_of_worship,drinking_water,water_point", "nwr/man_made=cross,water_tap",
    "n/summit:cross", "n/place=town,village,hamlet,locality,isolated_dwelling", "nwr/historic", "nwr/waterway=river,canal,waterfall",
    "r/type=restriction", "r/route=hiking,foot,mtb"] + [f"nwr/name={a}*" for a in ALP.split("|")]
ROADS = frozenset(("primary primary_link secondary secondary_link tertiary tertiary_link unclassified residential living_street service cycleway pedestrian "
    "road path track footway bridleway steps via_ferrata").split())
PLACES = frozenset("town village hamlet locality isolated_dwelling".split())
MONUMENTS = frozenset("monument memorial archaeological_site ruins city_gate citywalls palace manor monastery tower fort aqueduct mine bunker".split())
PLAQUES = frozenset("plaque blue_plaque stolperstein ghost_bike bench".split())
SIGHTS = frozenset("attraction museum zoo".split())
NATURE = frozenset("cave_entrance arch gorge rock stone spring hot_spring geyser".split())
NOT_LAKES = frozenset("river canal stream ditch drain wastewater fountain pool basin lock moat rapids fish_pass reflecting_pool".split())
NOT_WATER = frozenset("stream ditch drain wastewater fountain pool basin moat fish_pass reflecting_pool".split())
ALP_NAME = re.compile(f"^({ALP}) ")


def is_place(t, node):
    g = t.get; name = "name" in t
    if node and (g("natural") in ("peak", "saddle", "volcano") or g("mountain_pass") == "yes" or g("man_made") == "cross" or g("summit:cross") == "yes"
            or g("tourism") == "viewpoint" or g("place") in PLACES and name or g("historic") in ("wayside_cross", "wayside_shrine")
            or g("natural") == "tree" and g("denotation") == "natural_monument"):
        return True
    return (g("tourism") in ("alpine_hut", "wilderness_hut") or g("amenity") in ("place_of_worship", "shelter") or g("historic") == "castle"
        or name and "highway" not in t and ALP_NAME.match(t["name"]) is not None
        or name and (g("historic") in MONUMENTS and g("memorial") not in PLAQUES or g("tourism") in SIGHTS or g("natural") in NATURE)
        or g("waterway") == "waterfall")


def is_lake(t):
    return t.get("natural") == "water" and ("name" in t and t.get("water") not in NOT_LAKES or t.get("water") in ("lake", "reservoir"))


def is_water(t, way):
    g = t.get
    if way and (g("waterway") in ("river", "canal") and g("tunnel") not in ("yes", "culvert", "flooded") and g("intermittent") != "yes" or g("natural") == "coastline"):
        return True
    return g("natural") == "water" and g("water") not in NOT_WATER


def is_point(t, node):
    """Drinking water, springs and huts, for the layers of the map."""
    g = t.get
    return (g("amenity") in ("drinking_water", "water_point") or g("man_made") == "water_tap" or node and g("natural") == "spring"
        or g("tourism") in ("alpine_hut", "wilderness_hut"))


# ---- geometry, in whole numbers (1e-7 degrees)
def crosses(ax, ay, bx, by, w, s, e, n):
    """Whether the segment touches the rectangle, edges included."""
    if max(ax, bx) < w or min(ax, bx) > e or max(ay, by) < s or min(ay, by) > n: return False
    if w <= ax <= e and s <= ay <= n or w <= bx <= e and s <= by <= n: return True
    dx, dy = bx - ax, by - ay
    side = [dx * (y - ay) - dy * (x - ax) for x, y in ((w, s), (w, n), (e, s), (e, n))]
    return not (min(side) > 0 or max(side) < 0)


def near(v, size):
    """The tiles of a coordinate along one axis: two if it is right on the edge."""
    k = v // size
    return (k - 1, k) if v % size == 0 else (k,)


def tiles_of(xs, ys):
    """The tiles (row, column) touched by a line."""
    i0, i1, j0, j1 = min(ys) // LAT, max(ys) // LAT, min(xs) // LON, max(xs) // LON
    if i0 == i1 and j0 == j1 and min(ys) % LAT and min(xs) % LON: return {(i0, j0)}
    out = {(i, j) for x, y in zip(xs, ys) for i in near(y, LAT) for j in near(x, LON)}
    for k in range(1, len(xs)):
        ax, ay, bx, by = xs[k - 1], ys[k - 1], xs[k], ys[k]
        if ax // LON == bx // LON and ay // LAT == by // LAT: continue
        for i in range(min(ay, by) // LAT, max(ay, by) // LAT + 1):
            for j in range(min(ax, bx) // LON, max(ax, bx) // LON + 1):
                if (i, j) not in out and crosses(ax, ay, bx, by, j * LON, i * LAT, (j + 1) * LON, (i + 1) * LAT): out.add((i, j))
    return out


def deg(v):
    """Whole number to degrees, without rounding noise."""
    s = "-" if v < 0 else ""; v = abs(v)
    return s + (f"{v // 10_000_000}.{v % 10_000_000:07d}".rstrip("0").rstrip("."))


def geometry(xs, ys, tile=None):
    """The points; with a tile, null for those whose segments do not touch it."""
    if tile is None: keep = [True] * len(xs)
    else:
        i, j = tile; r = (j * LON, i * LAT, (j + 1) * LON, (i + 1) * LAT); keep = [r[0] <= x <= r[2] and r[1] <= y <= r[3] for x, y in zip(xs, ys)]
        for k in range(1, len(xs)):
            if not (keep[k - 1] and keep[k]) and crosses(xs[k - 1], ys[k - 1], xs[k], ys[k], *r): keep[k - 1] = keep[k] = True
    return "[" + ",".join(f'{{"lat":{deg(y)},"lon":{deg(x)}}}' if q else "null" for x, y, q in zip(xs, ys, keep)) + "]"


# ---- the order of Overpass ("qt"): by square of a quadtree, then by id. Among routes that are worth the same the app keeps the first it meets,
# so another order gives other results, just as good but impossible to compare. The rules are those of its index_computations.h.
def spread(v):
    """The 16 bits of v on the even places."""
    for shift, mask in ((8, 0x00ff00ff), (4, 0x0f0f0f0f), (2, 0x33333333), (1, 0x55555555)): v = (v | v << shift) & mask
    return v


def row_col(x, y): return (y + 910_000_000) >> 16, ((x & 0xffffffff) >> 16) ^ 0x8000


def square(l):
    """The square that holds the ranges (row from, to, column from, to): its number, with a flag for the size, and the range it covers itself."""
    a, b, c, d = min(t[0] for t in l), max(t[1] for t in l), min(t[2] for t in l), max(t[3] for t in l)
    if a == b and c == d: return spread(a) << 1 | spread(c), (a, b, c, d)
    for k in range(7):
        half = ~((1 << (2 * k + 1)) - 1)
        if (b & half) - (a & half) < 4 << 2 * k and (d & half) - (c & half) < 4 << 2 * k:
            a &= half; c &= half; size = (4 << 2 * k) - 1
            return (spread(a) << 1 | spread(c)) | 0x80000000 | 1 << k, (a, a + size, c, c + size)
    return 0x80000080, (0, 0x7fff, 0, 0xffff)


def line_square(xs, ys):
    (a, c), (b, d) = row_col(min(xs), min(ys)), row_col(max(xs), max(ys))
    return square([(a, b, c, d)])


def rank(kind, number, ident): return b"%d%08x%d%012x" % (kind, number & 0x7fffffff, number >> 31, ident)          # as long for all: it is cut off afterwards
RANK = 1 + 8 + 1 + 12


dumps = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))


class Spill:
    """Text kept on disk, one file for each tile and part: a whole country does not fit in memory."""
    def __init__(self, folder): self.folder, self.held, self.size = folder, collections.defaultdict(list), 0
    def path(self, tile, what): return os.path.join(self.folder, f"{tile[0]}_{tile[1]}_{what}")
    def add(self, tile, what, data):
        self.held[tile, what].append(data); self.size += len(data)
        if self.size > 400_000_000: self.flush()
    def flush(self):
        for (tile, what), l in self.held.items():
            with open(self.path(tile, what), "ab") as f: f.writelines(l)
        self.held.clear(); self.size = 0
    def read(self, tile, what):
        p = self.path(tile, what)
        return open(p, "rb").read() if os.path.exists(p) else b""
    def sorted(self, tile, what): return b"".join(l[RANK:] for l in sorted(self.read(tile, what).splitlines(True)))


def read_poly(path):
    """The area of the extract (the format of Osmosis: rings of "lon lat", a name with ! in front is a hole)."""
    area, holes, ring, hole = [], [], None, False
    for line in open(path, encoding="utf-8").read().splitlines()[1:]:
        t = line.split()
        if not t: continue
        if ring is None:
            if t[0] == "END": break
            ring, hole = [], t[0].startswith("!")
        elif t[0] == "END": (holes if hole else area).append(Polygon(ring).buffer(0)); ring = None
        else: ring.append((float(t[0]), float(t[1])))
    return unary_union(area).difference(unary_union(holes)) if holes else unary_union(area)


def main(extract, poly, name, out):
    began = time.time()
    def say(text): print(f"{time.time() - began:6.0f} s  {text}", flush=True)
    os.makedirs(out, exist_ok=True)
    date = subprocess.run(["osmium", "fileinfo", "-g", "header.option.osmosis_replication_timestamp", extract], capture_output=True, text=True).stdout.strip()
    area = read_poly(poly); inside = prep(area); w, s, e, n = area.bounds
    wanted = {(i, j) for i in range(int(s * 10) - 1, int(n * 10) + 2) for j in range(int(w / 0.15) - 1, int(e / 0.15) + 2)
        if inside.contains(box(j * LON / 1e7, i * LAT / 1e7, (j + 1) * LON / 1e7, (i + 1) * LAT / 1e7))}
    say(f"{len(wanted)} tiles wholly inside the area; data of {date or 'unknown date'}")
    work = tempfile.mkdtemp(dir=out); small = os.path.join(work, "small.osm.pbf")
    subprocess.run(["osmium", "tags-filter", "--no-progress", "-o", small, extract, *COARSE], check=True)
    say(f"filtered: {os.path.getsize(extract) >> 20} -> {os.path.getsize(small) >> 20} MB")

    # ---- the relations first: they say which ways and nodes are needed besides those with their own tags
    rels = []; way_ids = set(); node_ids = set(); shapes = set()
    for o in osmium.FileProcessor(small, osmium.osm.RELATION):
        t = dict(o.tags); kinds = set()
        if t.get("type") == "restriction": kinds.add("restrictions")
        if t.get("route") in ("hiking", "foot", "mtb"): kinds.add("trails")
        if is_place(t, False): kinds.add("places")
        if is_point(t, False): kinds.add("points")
        if is_lake(t): kinds.add("lakes")
        if is_water(t, False): kinds.add("water")
        if not kinds: continue
        m = [(x.type, x.ref, x.role) for x in o.members]; rels.append((o.id, kinds, t, m))
        for kind, ref, _ in m:
            if kind == "w":
                way_ids.add(ref)
                if kinds & {"places", "lakes", "water", "points"}: shapes.add(ref)
            elif kind == "n": node_ids.add(ref)
    trail_ways = {ref for _, k, _, m in rels if "trails" in k for kind, ref, _ in m if kind == "w"}
    say(f"{len(rels)} relations")

    spill = Spill(work)
    def put(tiles, what, order, text):
        data = order + text.encode() + b",\n"
        for c in tiles:
            if c in wanted: spill.add(c, what, data)
    signals = {}; member_nodes = {}
    for o in osmium.FileProcessor(small, osmium.osm.NODE).with_filter(osmium.filter.EmptyTagFilter()):
        t = dict(o.tags); y, x = round(o.location.lat * 1e7), round(o.location.lon * 1e7); order = rank(0, line_square([x], [y])[0], o.id)
        if t.get("highway") == "traffic_signals": signals[o.id] = dumps({"type": "node", "id": o.id, "tags": t})
        for yes, what in ((is_place(t, True), "places"), (is_lake(t), "lakes"), (is_point(t, True), "points")):
            if yes: put([(i, j) for i in near(y, LAT) for j in near(x, LON)], what, order, f'{{"type":"node","id":{o.id},"lat":{deg(y)},"lon":{deg(x)},"tags":{dumps(t)}}}')
    if node_ids:
        for o in osmium.FileProcessor(small, osmium.osm.NODE).with_filter(osmium.filter.IdFilter(node_ids)):
            member_nodes[o.id] = (round(o.location.lon * 1e7), round(o.location.lat * 1e7))
    say(f"{len(signals)} traffic lights, {len(member_nodes)} nodes of relations")

    way_tiles = {}; way_covers = {}; way_shape = {}; n_roads = 0
    for o in osmium.FileProcessor(small, osmium.osm.NODE | osmium.osm.WAY).with_locations().with_filter(osmium.filter.EntityFilter(osmium.osm.WAY)):
        t = dict(o.tags); ids = []; xs = []; ys = []
        for p in o.nodes:
            if p.location.valid(): ids.append(p.ref); xs.append(p.x); ys.append(p.y)
        if not ids: continue
        road = t.get("highway") in ROADS; place = is_place(t, False); point = is_point(t, False); lake = is_lake(t); water = is_water(t, True); member = o.id in way_ids
        if not (road or place or point or lake or water or member): continue
        tiles = tiles_of(xs, ys); number, covers = line_square(xs, ys); order = rank(1, number, o.id)
        if member: way_tiles[o.id] = tiles; way_covers[o.id] = covers
        if o.id in shapes: way_shape[o.id] = (xs, ys)
        here = tiles & wanted
        if not here: continue
        if road:
            n_roads += 1
            put(here, "ways", order, f'{{"type":"way","id":{o.id},"nodes":{dumps([p.ref for p in o.nodes])},"tags":{dumps(t)}}}')
            points = np.empty(len(ids), dtype=[("id", "<i8"), ("x", "<i4"), ("y", "<i4")]); points["id"], points["x"], points["y"] = ids, xs, ys
            for c in here: spill.add(c, "road_nodes", points.tobytes())
        if place or point:
            y, x = (min(ys) + max(ys)) // 2, (min(xs) + max(xs)) // 2
            for yes, what in ((place, "places"), (point, "points")):
                if yes: put(here, what, order, f'{{"type":"way","id":{o.id},"center":{{"lat":{deg(y)},"lon":{deg(x)}}},"tags":{dumps(t)}}}')
        for yes, what in ((lake, "lakes"), (water, "water")):
            if yes:
                for c in here: put([c], what, order, f'{{"type":"way","id":{o.id},"geometry":{geometry(xs, ys, c)},"tags":{dumps(t)}}}')
        if o.id in trail_ways:       # the whole line, as Overpass gives it
            put(here, "trail_ways", order, f'{{"type":"way","id":{o.id},"geometry":{geometry(xs, ys)}}}')
    say(f"{n_roads} roads")

    for rid, kinds, t, m in rels:
        tiles = set()
        for kind, ref, _ in m:
            if kind == "w": tiles |= way_tiles.get(ref, set())
            elif kind == "n" and ref in member_nodes: x, y = member_nodes[ref]; tiles |= {(i, j) for i in near(y, LAT) for j in near(x, LON)}
        here = tiles & wanted
        if not here: continue
        covers = [way_covers[ref] for kind, ref, _ in m if kind == "w" and ref in way_covers]
        for kind, ref, _ in m:
            if kind == "n" and ref in member_nodes: a, b = row_col(*member_nodes[ref]); covers.append((a, a, b, b))
        order = rank(2, square(covers)[0], rid)
        full = {"w": "way", "n": "node", "r": "relation"}
        for what in kinds & {"restrictions", "trails"}:
            put(here, what, order, dumps({"type": "relation", "id": rid, "members": [{"type": full[k], "ref": r, "role": role} for k, r, role in m], "tags": t}))
        if kinds & {"places", "points"}:
            l = [way_shape[r] for k, r, _ in m if k == "w" and r in way_shape] + [([member_nodes[r][0]], [member_nodes[r][1]]) for k, r, _ in m if k == "n" and r in member_nodes]
            x = (min(min(a) for a, _ in l) + max(max(a) for a, _ in l)) // 2; y = (min(min(b) for _, b in l) + max(max(b) for _, b in l)) // 2
            for what in kinds & {"places", "points"}: put(here, what, order, f'{{"type":"relation","id":{rid},"center":{{"lat":{deg(y)},"lon":{deg(x)}}},"tags":{dumps(t)}}}')
        for what in kinds & {"lakes", "water"}:
            for c in here:
                inner = ",".join(f'{{"type":"way","ref":{r},"role":{dumps(role)},"geometry":{geometry(*way_shape[r], c)}}}'
                    for k, r, role in m if k == "w" and r in way_shape and c in way_tiles[r])
                put([c], what, order, f'{{"type":"relation","id":{rid},"members":[{inner}],"tags":{dumps(t)}}}')
    spill.flush(); say("relations written")

    # ---- the files
    def packed(text): return gzip.compress(b'{"elements":[' + text.rstrip(b",\n") + b"]}", 9, mtime=0)
    index = {}; at = 0; total = collections.Counter()
    with open(os.path.join(out, name + ".bin"), "wb") as f:
        for c in sorted(wanted):
            points = np.unique(np.frombuffer(spill.read(c, "road_nodes"), dtype=[("id", "<i8"), ("x", "<i4"), ("y", "<i4")]))
            number = spread((points["y"].astype("<i8") + 910_000_000) >> 16) << 1 | spread((points["x"].astype("<i8") & 0xffffffff) >> 16 ^ 0x8000)
            points = points[np.lexsort((points["id"], number))]
            nodes = b"".join(f'{{"type":"node","id":{i},"lat":{deg(y)},"lon":{deg(x)}}},\n'.encode() for i, x, y in points.tolist())
            lit = b"".join(signals[i].encode() + b",\n" for i in points["id"].tolist() if i in signals)
            texts = (nodes + lit + spill.sorted(c, "ways"), spill.sorted(c, "places") + spill.sorted(c, "lakes"), spill.sorted(c, "restrictions"),
                spill.sorted(c, "trails") + spill.sorted(c, "trail_ways"), spill.sorted(c, "water"), spill.sorted(c, "points"))
            l = [packed(x) for x in texts]
            for what, x in zip(PARTS, l): f.write(x); total[what] += len(x)
            index[f"{c[0]}_{c[1]}"] = [at, *map(len, l)]; at += sum(map(len, l))
    with open(os.path.join(out, name + ".json"), "w", encoding="utf-8") as f:
        f.write(dumps({"format": 1, "name": name, "data": date, "file": name + ".bin", "size": at, "parts": PARTS, "tiles": index,
            "licence": "ODbL 1.0, (c) OpenStreetMap contributors, https://www.openstreetmap.org/copyright"}))
    shutil.rmtree(work)
    big = sorted((sum(v[1:]), k) for k, v in index.items())
    say(f"{len(index)} tiles, {at / 1e6:.0f} MB: " + ", ".join(f"{k} {v / 1e6:.0f}" for k, v in total.items()))
    say(f"a tile: half are under {big[len(big) // 2][0] / 1e6:.2f} MB, the largest {big[-1][1]} {big[-1][0] / 1e6:.1f} MB")


if __name__ == "__main__":
    if len(sys.argv) != 5: sys.exit(__doc__)
    main(*sys.argv[1:])
