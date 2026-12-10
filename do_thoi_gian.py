from timeit import repeat
from phong_thi import ExamRoom
from ai_phong_thi import move_all_to_backup

# Tái hiện nguyên thuật toán AI cũ, chỉ dùng để đo đối chứng.
def old_move(room):
    queue = list(room.waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    room.waiting.clear()
    return moved

if __name__ == '__main__':
    previous = None
    for n in (25000, 50000, 100000):
        times = []
        for fn in (old_move, move_all_to_backup):
            room = ExamRoom(2)
            codes = [f'HV{i:04d}' for i in range(n)]
            t = min(repeat(lambda: fn(room), setup=lambda: room.waiting.extend(codes), number=1, repeat=3))*1000
            times.append(t)
        ratios = [t/p for t,p in zip(times, previous)] if previous else None
        print(f'| {n} | {times[0]:.3f} | {ratios[0]:.2f} | {times[1]:.3f} | {ratios[1]:.2f} |' if ratios else f'| {n} | {times[0]:.3f} | — | {times[1]:.3f} | — |')
        previous = times
