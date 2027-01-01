"""Kho khoá-giá trị theo quorum Gifford: kiểm tra NR + NW > N và NW > N/2 trên các cấu hình mô phỏng."""
import random
from itertools import combinations

N = 7

def validate(n, nr, nw):
    """Trả về danh sách điều kiện bị vi phạm (rỗng = hợp lệ)."""
    if not (1 <= nr <= n and 1 <= nw <= n):
        return [f"NR, NW phải nằm trong 1..{n}"]
    errors = []
    if nr + nw <= n: errors.append("NR + NW <= N: read quorum có thể không giao write quorum")
    if 2 * nw <= n: errors.append("NW <= N/2: hai write quorum có thể rời nhau")
    return errors

class Store:
    def __init__(self, n, nr, nw, strict=True, seed=1):
        if strict and validate(n, nr, nw):
            raise ValueError("; ".join(validate(n, nr, nw)))
        self.n, self.nr, self.nw = n, nr, nw
        self.data = [{} for _ in range(n)]          # mỗi replica: key -> (version, value)
        self.up = [True] * n
        self.rng = random.Random(seed)

    def quorum(self, size, members=None):
        if members is None:
            alive = [i for i in range(self.n) if self.up[i]]
            if len(alive) < size:
                raise RuntimeError(f"không đủ quorum: cần {size}, còn {len(alive)}")
            members = self.rng.sample(alive, size)
        return sorted(members)

    def latest(self, key, members):
        return max((self.data[i].get(key, (0, None)) for i in members), key=lambda e: e[0])

    def write(self, key, value, members=None):
        q = self.quorum(self.nw, members)
        ver = self.latest(key, q)[0] + 1
        for i in q: self.data[i][key] = (ver, value)
        print(f"  WRITE {key}={value!r} v{ver} -> {names(q)}")
        return ver

    def read(self, key, members=None):
        q = self.quorum(self.nr, members)
        ver, value = self.latest(key, q)
        print(f"  READ  {key} <- {names(q)} = {value!r} v{ver}")
        return value

def names(q): return ",".join(f"S{i+1}" for i in q)

def intersect(n, a, b):
    """Vét cạn: mọi quorum cỡ a có giao mọi quorum cỡ b không."""
    return all(set(x) & set(y) for x in combinations(range(n), a) for y in combinations(range(n), b))

def main():
    print(f"=== 1. Đối chiếu bất đẳng thức với vét cạn (N={N}) ===")
    for nr in range(1, N + 1):
        for nw in range(1, N + 1):
            assert (not validate(N, nr, nw)) == (intersect(N, nr, nw) and intersect(N, nw, nw))
    print(f"  Đúng với cả {N*N} cấu hình (NR, NW)")

    for title, nr, nw in [("Đọc nhiều", 1, 7), ("Cân bằng", 3, 5), ("Ghi nhiều", 4, 4)]:
        print(f"\n=== 2. {title}: NR={nr}, NW={nw} ===")
        s = Store(N, nr, nw)
        for k in range(1, 4):
            s.write("x", f"v{k}")
            assert s.read("x") == f"v{k}"
        for _ in range(500):                       # nhiều quorum ngẫu nhiên, không in
            q_w, q_r = s.quorum(nw), s.quorum(nr)
            assert set(q_w) & set(q_r)
        print(f"  Chịu được {N-nr} node chết khi đọc, {N-nw} node chết khi ghi")

        for dead in range(N + 1):                  # kịch bản node chết
            s.up = [i >= dead for i in range(N)]
            alive = N - dead
            can = []
            for size in (nr, nw):
                try: s.quorum(size); can.append(True)
                except RuntimeError: can.append(False)
            assert can == [alive >= nr, alive >= nw]
            print(f"  chết {dead}: đọc {'được' if can[0] else 'KHÔNG'}, ghi {'được' if can[1] else 'KHÔNG'}")

    print("\n=== 3. Cấu hình sai bị từ chối ===")
    for nr, nw in [(3, 4), (5, 3), (2, 2)]:
        try: Store(N, nr, nw); raise AssertionError("phải bị từ chối")
        except ValueError as e: print(f"  NR={nr}, NW={nw}: {e}")

    print("\n=== 4. Hậu quả nếu bỏ kiểm tra ===")
    print(" a) NR=3, NW=4: đọc dữ liệu cũ")
    s = Store(N, 3, 4, strict=False)
    s.write("x", "moi", members=[0, 1, 2, 3])
    assert s.read("x", members=[4, 5, 6]) is None
    print(" b) NR=5, NW=3: hai lần ghi cùng version")
    s = Store(N, 5, 3, strict=False)
    v1 = s.write("x", "A", members=[0, 1, 2])
    v2 = s.write("x", "B", members=[3, 4, 5])
    assert v1 == v2 == 1
    print("  Xung đột ghi-ghi: A và B đều là v1")
    print("\n[SYSTEM] PASS")

if __name__ == "__main__":
    main()
