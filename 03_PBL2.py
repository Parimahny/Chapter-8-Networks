import random


def simulate(n, p):
    sent = 0
    for _ in range(n):
        while True:
            sent += 1
            if random.random() >= p:
                break
    return sent


if __name__ == '__main__':
    random.seed(42)
    n = 1000
    delay_ms = 200
    print('Network delay (ms):', delay_ms)
    for p in (0.05, 0.10):
        sent = simulate(n, p)
        print(f'Error rate: {p:.0%}')
        print('Total sent:', sent)
        print('Retransmissions:', sent - n)
        print(f'Theoretical mean: {n/(1-p):.2f}')
        print(f'Success ratio: {100*n/sent:.2f}%')
        print('-' * 25)
