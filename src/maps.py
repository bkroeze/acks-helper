import random

def get_terrain(q: int, r: int, seed: int = 42) -> str:
    """Deterministic terrain – same (q,r) always gives same result"""
    random.seed(hash((q, r, seed)) % (2**32))
    roll = random.random()
    if roll < 0.12: return 'desert'
    if roll < 0.28: return 'swamp'
    if roll < 0.48: return 'mountain'
    if roll < 0.68: return 'hills'
    if roll < 0.85: return 'forest'
    return 'plains'

def render_view(center_q=0, center_r=0, radius=7):
    symbols = {'plains': '·', 'forest': '♣', 'hills': '◥', 'mountain': '▲',
               'swamp': '~', 'desert': '≈'}
    
    print(f"Sample Procedural Hex Map (centered on player @ at {center_q},{center_r})\n")
    
    for r_offset in range(-radius, radius + 1):
        r = center_r + r_offset
        line = " " * abs(r_offset)               # stagger for pointy-top look
        for q_offset in range(-radius, radius + 1):
            q = center_q + q_offset
            # cube distance check so we get a nice hex-shaped viewport
            s = -q - r
            s_c = -center_q - center_r
            dist = (abs(q - center_q) + abs(r - center_r) + abs(s - s_c)) // 2
            if dist > radius:
                continue
            terrain = get_terrain(q, r)
            sym = symbols[terrain]
            if q == center_q and r == center_r:
                sym = '@'                          # your character
            line += f" {sym} "
        print(line.rstrip())

# Try it!
render_view(center_q=0, center_r=0, radius=7)