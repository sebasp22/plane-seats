
TOTAL_SEATS = 20
SEATS_PER_ROW = 4
EMERGENCY_ROWS = {2, 3}
FIRST_CLASS_ROWS = {1}
FIRST_CLASS_FEE = 50
BASE_PRICE = 100

def row_of(seat):
    return (seat - 1) // SEATS_PER_ROW + 1

def show_map(taken):
    print('\nSeat map: (X = taken, E = emergency, F = first-class)')
    for r in range(1, TOTAL_SEATS // SEATS_PER_ROW + 1):
        row_cells = []
        for c in range(1, SEATS_PER_ROW + 1):
            s = (r - 1) * SEATS_PER_ROW + c
            if s in taken:
                cell = f"[{s:2d}:X]"
            else:
                flags = ''
                if r in FIRST_CLASS_ROWS:
                    flags += 'F'
                if r in EMERGENCY_ROWS:
                    flags += 'E'
                cell = f"[{s:2d}:{flags or ' '}]"
            row_cells.append(cell)
        print(' '.join(row_cells))
    print()

def yes_no(prompt):
    while True:
        ans = input(prompt + ' (y/n): ').strip().lower()
        if ans in ('y', 'yes'):
            return True
        if ans in ('n', 'no'):
            return False
        print('Please answer y or n.')

def parse_seats(raw):
    parts = [p.strip() for p in raw.split(',') if p.strip()]
    seats = []
    for p in parts:
        try:
            n = int(p)
            seats.append(n)
        except ValueError:
            print(f"Ignored invalid entry: {p}")
    seen = set(); out = []
    for s in seats:
        if s not in seen:
            seen.add(s); out.append(s)
    return out


def purchase_flow(taken):
    show_map(taken)
    raw = input('Enter seat numbers to buy (comma-separated) or "c" to cancel: ').strip()
    if not raw or raw.lower() == 'c':
        print('Cancelled.')
        return
    seats = parse_seats(raw)
    if not seats:
        print('No valid seats entered.')
        return

    to_buy = []
    total = 0

    for s in seats:
        if s < 1 or s > TOTAL_SEATS:
            print(f'Seat {s} out of range; skipped.')
            continue
        if s in taken:
            print(f'Seat {s} already taken; skipped.')
            continue
        r = row_of(s)
        if r in EMERGENCY_ROWS:
            print(f'Seat {s} is in an emergency row (row {r}).')
            ok = yes_no('Do you accept responsibility to assist in an emergency for this seat?')
            if not ok:
                print(f'You declined emergency responsibility for seat {s}; skipped.')
                continue
        price = BASE_PRICE + (FIRST_CLASS_FEE if r in FIRST_CLASS_ROWS else 0)
        to_buy.append((s, price))
        total += price

    if not to_buy:
        print('No seats selected for purchase after validation.')
        return

    print('\nSummary:')
    for s, p in to_buy:
        print(f' - Seat {s} -> ${p}')
    print(f'Total: ${total}')

    if yes_no('Confirm purchase'):
        for s, _ in to_buy:
            taken.add(s)
        print('Purchase successful. Seats confirmed:', ', '.join(str(s) for s, _ in to_buy))
    else:
        print('Purchase cancelled.')


def main():
    taken = set()  
    print('Simple Airplane Seat Booking')
    while True:
        print('\nOptions:')
        print('  1. Show seat map')
        print('  2. Purchase seats')
        print('  3. Show taken seats')
        print('  4. Quit')
        choice = input('Select option (1-4): ').strip()
        if choice == '1':
            show_map(taken)
        elif choice == '2':
            purchase_flow(taken)
        elif choice == '3':
            if taken:
                print('Taken seats:', ', '.join(map(str, sorted(taken))))
            else:
                print('No seats are taken yet.')
        elif choice == '4':
            print('Goodbye!')
            break
        else:
            print('Invalid option.')


if __name__ == '__main__':
    main()
