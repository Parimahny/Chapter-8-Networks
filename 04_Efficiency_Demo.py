def efficiency(tp, dp, ta, p, mode):
    if tp <= 0 or dp < 0 or ta < 0 or not 0 <= p < 1:
        raise ValueError('Invalid time or error probability')
    if mode not in ('full', 'half'):
        raise ValueError('Mode must be full or half')
    s = tp + 2 * dp + ta
    timeout = s if mode == 'half' else tp
    ex = s + timeout * p / (1 - p)
    return s, timeout, ex, 100 * tp / ex


if __name__ == '__main__':
    try:
        tp = float(input('D_TP (ms) [1]: ') or '1')
        dp = float(input('D_P (ms) [10]: ') or '10')
        ta = float(input('D_TA (ms) [0.1]: ') or '0.1')
        p = float(input('Error probability [0.05]: ') or '0.05')
        mode = (input('Mode (full/half) [full]: ') or 'full').lower()
        s, timeout, ex, e = efficiency(tp, dp, ta, p, mode)
        print(f'S = {s:.3f} ms')
        print(f'Timeout = {timeout:.3f} ms')
        print(f'E[X] = {ex:.3f} ms')
        print(f'Efficiency = {e:.2f}%')
    except ValueError as error:
        print(error)
