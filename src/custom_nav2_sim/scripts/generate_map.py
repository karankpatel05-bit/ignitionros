"""
generate_map.py — creates a PGM+YAML map matching custom_world.sdf.
Room: 20m x 20m.  Resolution: 0.05 m/px  → 400x400 pixels.
"""
import math

resolution = 0.05
size_m = 20.0
N = int(size_m / resolution)   # 400
cx = cy = N // 2               # 200

# Init: all unknown
grid = bytearray([205] * (N * N))

def idx(r, c): 
    return r * N + c

def fill_rect(c0, r0, c1, r1, val):
    for r in range(max(0, r0), min(N, r1)):
        for c in range(max(0, c0), min(N, c1)):
            grid[idx(r, c)] = val

def w2p(wx, wy):
    return int(cx + wx / resolution), int(cy - wy / resolution)

def box(wx, wy, hw, hh, val):
    c0, r0 = w2p(wx - hw, wy + hh)
    c1, r1 = w2p(wx + hw, wy - hh)
    fill_rect(min(c0,c1), min(r0,r1), max(c0,c1)+1, max(r0,r1)+1, val)

def circle(wx, wy, radius, val):
    pcx, pcy = w2p(wx, wy)
    r_px = int(math.ceil(radius / resolution)) + 1
    for r in range(max(0, pcy - r_px), min(N, pcy + r_px + 1)):
        for c in range(max(0, pcx - r_px), min(N, pcx + r_px + 1)):
            if (r - pcy)**2 + (c - pcx)**2 <= r_px**2:
                grid[idx(r, c)] = val

def rotated_box(wx, wy, half_len, half_thick, angle_rad, val):
    ca, sa = math.cos(angle_rad), math.sin(angle_rad)
    corners_world = [
        (wx + ca*half_len - sa*half_thick, wy + sa*half_len + ca*half_thick),
        (wx - ca*half_len - sa*half_thick, wy - sa*half_len + ca*half_thick),
        (wx + ca*half_len + sa*half_thick, wy + sa*half_len - ca*half_thick),
        (wx - ca*half_len + sa*half_thick, wy - sa*half_len - ca*half_thick),
    ]
    px_corners = [w2p(x, y) for x, y in corners_world]
    cmin = max(0, min(p[0] for p in px_corners) - 2)
    cmax = min(N, max(p[0] for p in px_corners) + 2)
    rmin = max(0, min(p[1] for p in px_corners) - 2)
    rmax = min(N, max(p[1] for p in px_corners) + 2)
    inv_ca, inv_sa = ca, -sa
    for r in range(rmin, rmax):
        for c in range(cmin, cmax):
            wpx = (c - cx) * resolution
            wpy = (cy - r) * resolution
            lx =  inv_ca * (wpx - wx) + inv_sa * (wpy - wy)
            ly = -inv_sa * (wpx - wx) + inv_ca * (wpy - wy)
            if abs(lx) <= half_len and abs(ly) <= half_thick:
                grid[idx(r, c)] = val

# ── 1. Free space interior ───────────────────────────────────────────────────
inner = int((size_m / 2.0 - 0.2) / resolution)
fill_rect(cx - inner, cy - inner, cx + inner, cy + inner, 254)

# ── 2. Outer walls ──────────────────────────────────────────────────────────
wt = 4
border = int((size_m / 2.0) / resolution)
fill_rect(0, cy - border - wt, N, cy - border + wt, 0)
fill_rect(0, cy + border - wt, N, cy + border + wt, 0)
fill_rect(cx + border - wt, 0, cx + border + wt, N, 0)
fill_rect(cx - border - wt, 0, cx - border + wt, N, 0)

# ── 3. Static Obstacles ──────────────────────────────────────────────────────
box(4, 4, 0.4, 0.4, 0)                  # pillar
box(-5, 2, 2.0, 0.2, 0)                 # wide barrier
box(2, -5, 1.5, 0.15, 0)                # L-wall A
box(3.35, -6.35, 0.15, 1.5, 0)          # L-wall B
circle(-6, -6, 0.7, 0)                  # cylinder
rotated_box(6, -6, 1.5, 0.15, 0.785, 0) # diag wall
box(-7, 6, 0.4, 0.4, 0)                 # box a
box(-8, 7, 0.4, 0.4, 0)                 # box b

# Dynamic obstacles are moving, so we intentionally DO NOT bake them into the initial static map.
# Nav2 will see them autonomously via Lidar!

# ── Write PGM ────────────────────────────────────────────────────────────────
out_pgm = '/home/karan/ignitionros2_ws/src/custom_nav2_sim/maps/custom_map.pgm'
out_yaml = '/home/karan/ignitionros2_ws/src/custom_nav2_sim/maps/custom_map.yaml'

with open(out_pgm, 'wb') as f:
    f.write(f"P5\n{N} {N}\n255\n".encode('ascii'))
    f.write(grid)

origin = -(N // 2) * resolution
with open(out_yaml, 'w') as f:
    f.write(f"image: custom_map.pgm\nresolution: {resolution}\norigin: [{origin:.2f}, {origin:.2f}, 0.0]\nnegate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.196\n")

print(f"Map generated successfully: {N}x{N} px  ({size_m}m x {size_m}m)")
