import random


def stop_and_wait(n=20, p_error=0.1, p_ack_loss=0.05, max_attempts=10, verbose=False):
    sn = rn = sent = delivered = confirmed = errors = ack_losses = 0
    for i in range(n):
        for attempt in range(max_attempts):
            sent += 1
            if random.random() < p_error:
                errors += 1
                if verbose:
                    print(f'Packet {i+1}, SN={sn}: error, retry')
                continue
            if sn == rn:
                delivered += 1
                rn = 1 - rn
            if random.random() < p_ack_loss:
                ack_losses += 1
                if verbose:
                    print(f'Packet {i+1}, SN={sn}: ACK lost, retry')
                continue
            confirmed += 1
            if verbose:
                print(f'Packet {i+1}, SN={sn}: ACK RN={rn}')
            sn = 1 - sn
            break
        else:
            # Stop if the retry limit is reached.
            break
    return confirmed, sent, delivered, errors, ack_losses


if __name__ == '__main__':
    random.seed(42)
    ok, sent, delivered, errors, lost = stop_and_wait(verbose=True)
    print('Delivered:', delivered)
    print('Confirmed:', ok)
    print('Total sent:', sent)
    print('Packet errors:', errors)
    print('ACK losses:', lost)
    print('Retransmissions:', errors + lost - (ok < 20))
    print(f'Success ratio: {100*ok/sent:.2f}%')
