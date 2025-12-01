import numpy as np
import matplotlib.pyplot as plt

def generate_stream(num_bits):
    
    bits = np.random.randint(0, 2, num_bits)
    return bits


def modulate_qpsk(bits):
    if len(bits) % 2 != 0:
        bits = bits[:-1]
    
    paired_bits = bits.reshape(-1,2)

    symbols = np.zeros(len(paired_bits), dtype=complex)

    for i, pair in enumerate(paired_bits):
        b0, b1 = pair

        real = 1 if b0 == 0 else -1

        imag = 1 if b1 == 0 else -1

        symbols[i] = complex(real,imag)
    
    return symbols

def add_awgn_noise(symbols, snr_db):
    signal_power = np.mean(np.abs(symbols)**2)

    snr_linear = 10**(snr_db / 10.0)

    noise_power = signal_power / snr_linear

    noise_std = np.sqrt(noise_power / 2)

    noise = (np.random.normal(0, noise_std, len(symbols)) + 1j * np.random.normal(0, noise_std, len(symbols)))

    received_symbols = symbols + noise

    return received_symbols


def demodulate_qpsk(rx_symbols):

    rx_bits = np.zeros(len(rx_symbols) * 2, dtype=int)

    for i, sym in enumerate(rx_symbols):
        bit0 = 0 if sym.real > 0 else 1
        bit1 = 0 if sym.imag > 0 else 1

        rx_bits[2*i] = bit0
        rx_bits[2*i + 1] = bit1
    return rx_bits

def calculate_ber(tx_bits, rx_bits):

    length = min(len(tx_bits), len(rx_bits))
    tx = tx_bits[:length]
    rx = rx_bits[:length]

    bit_errors = np.sum(tx != rx)
    ber = bit_errors / length
    return ber, bit_errors

if __name__ == "__main__":

    BIT_SAYISI = 10000
    SNR_DB_VALUE = 20
    
    print(f"--- SİMÜLASYON BAŞLIYOR (SNR: {SNR_DB_VALUE} dB) ---")

    tx_bits = generate_stream(BIT_SAYISI)

    tx_symbols = modulate_qpsk(tx_bits)
    
    rx_symbols = add_awgn_noise(tx_symbols, SNR_DB_VALUE)

    rx_bits = demodulate_qpsk(rx_symbols)

    ber, num_errors = calculate_ber(tx_bits, rx_bits)
    
    print(f"Gönderilen Bit Sayısı : {len(tx_bits)}")
    print(f"Hatalı Bit Sayısı     : {num_errors}")
    print(f"Bit Hata Oranı (BER)  : {ber:.6f}")
    
    if ber == 0:
        print("MÜKEMMEL İLETİŞİM! (SNR çok yüksek)")
    else:
        print(f"Verinin %{ber*100:.2f}'si bozuldu.")

    
    plt.figure(figsize=(6, 6))
    plt.scatter(rx_symbols.real, rx_symbols.imag, c='blue', alpha=0.3, s=5, label='Alınan (Noisy)')
    
    plt.axhline(0, color='black', linestyle='--')
    plt.axvline(0, color='black', linestyle='--')
    plt.title(f'QPSK - SNR: {SNR_DB_VALUE} dB | BER: {ber:.5f}')
    plt.xlabel('In-Phase (I)')
    plt.ylabel('Quadrature (Q)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()



