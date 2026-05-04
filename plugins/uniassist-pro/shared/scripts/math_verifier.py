"""
UniAssist Pro — Math Verifier
Programmatic verification of common CS/IT calculations.

Usage:
    from math_verifier import MathVerifier
    mv = MathVerifier()

    # Shannon capacity
    result = mv.shannon_capacity(bandwidth_hz=2_000_000, snr=15)
    print(result)  # {'capacity_bps': 8000000, 'capacity_mbps': 8.0, 'formula': 'C = B * log2(1 + SNR)', ...}

    # Mesh topology cables
    result = mv.mesh_cables(n_devices=15)
    print(result)  # {'cables': 105, 'formula': 'n(n-1)/2', ...}

    # Nyquist bit rate
    result = mv.nyquist_bitrate(bandwidth_hz=3000, levels=4)
    print(result)  # {'bitrate_bps': 12000, ...}

    # Verify a student's answer
    check = mv.verify("shannon_capacity", student_answer=8_000_000, bandwidth_hz=2_000_000, snr=15)
    print(check)  # {'correct': True, 'expected': 8000000, 'student': 8000000}
"""

import math


class MathVerifier:
    """Programmatic calculator and verifier for CS/IT formulas."""

    # ============ NETWORK TOPOLOGY ============

    def mesh_cables(self, n_devices):
        """Calculate cables needed for full mesh topology: n(n-1)/2"""
        cables = n_devices * (n_devices - 1) // 2
        return {
            'cables': cables,
            'formula': 'n(n-1)/2',
            'substitution': f'{n_devices}({n_devices}-1)/2 = {n_devices}*{n_devices-1}/2 = {n_devices*(n_devices-1)}/2',
            'n_devices': n_devices,
            'working': f'{n_devices} * {n_devices - 1} / 2 = {cables}'
        }

    def mesh_io_ports(self, n_devices):
        """Calculate I/O ports per device in mesh: n-1"""
        ports = n_devices - 1
        return {
            'ports_per_device': ports,
            'formula': 'n-1',
            'n_devices': n_devices
        }

    def mesh_duplex_links(self, n_devices):
        """Calculate duplex links in mesh: n(n-1)/2"""
        return self.mesh_cables(n_devices)

    # ============ DATA RATE / CAPACITY ============

    def shannon_capacity(self, bandwidth_hz, snr):
        """Shannon capacity for noisy channel: C = B * log2(1 + SNR)"""
        capacity = bandwidth_hz * math.log2(1 + snr)
        return {
            'capacity_bps': capacity,
            'capacity_kbps': capacity / 1000,
            'capacity_mbps': capacity / 1_000_000,
            'formula': 'C = B * log2(1 + SNR)',
            'substitution': f'C = {bandwidth_hz:,} * log2(1 + {snr}) = {bandwidth_hz:,} * log2({1+snr})',
            'log2_value': math.log2(1 + snr),
            'bandwidth_hz': bandwidth_hz,
            'snr': snr,
            'working': f'{bandwidth_hz:,} * {math.log2(1+snr):.4f} = {capacity:,.0f} bps'
        }

    def nyquist_bitrate(self, bandwidth_hz, levels):
        """Nyquist bit rate for noiseless channel: BitRate = 2 * B * log2(L)"""
        bitrate = 2 * bandwidth_hz * math.log2(levels)
        return {
            'bitrate_bps': bitrate,
            'bitrate_kbps': bitrate / 1000,
            'bitrate_mbps': bitrate / 1_000_000,
            'formula': 'BitRate = 2 * B * log2(L)',
            'substitution': f'BitRate = 2 * {bandwidth_hz:,} * log2({levels})',
            'log2_levels': math.log2(levels),
            'bandwidth_hz': bandwidth_hz,
            'levels': levels,
            'bits_per_level': math.log2(levels),
            'working': f'2 * {bandwidth_hz:,} * {math.log2(levels):.4f} = {bitrate:,.0f} bps'
        }

    def snr_db(self, snr):
        """Convert SNR to dB: SNR_dB = 10 * log10(SNR)"""
        db = 10 * math.log10(snr)
        return {
            'snr_db': db,
            'formula': 'SNR_dB = 10 * log10(SNR)',
            'snr': snr,
            'working': f'10 * log10({snr}) = {db:.2f} dB'
        }

    def snr_from_db(self, snr_db):
        """Convert dB to SNR: SNR = 10^(SNR_dB/10)"""
        snr = 10 ** (snr_db / 10)
        return {
            'snr': snr,
            'formula': 'SNR = 10^(SNR_dB/10)',
            'snr_db': snr_db,
            'working': f'10^({snr_db}/10) = {snr:.2f}'
        }

    def bits_per_level(self, levels):
        """Bits needed per signal level: bits = log2(L)"""
        bits = math.log2(levels)
        return {
            'bits': bits,
            'formula': 'bits = log2(L)',
            'levels': levels
        }

    def levels_for_bits(self, bits):
        """Signal levels needed for given bits: L = 2^bits"""
        levels = 2 ** bits
        return {
            'levels': levels,
            'formula': 'L = 2^bits',
            'bits': bits
        }

    # ============ SIGNAL PROPERTIES ============

    def wavelength(self, frequency_hz, propagation_speed=3e8):
        """Wavelength: lambda = c / f"""
        wl = propagation_speed / frequency_hz
        return {
            'wavelength_m': wl,
            'formula': 'lambda = c / f',
            'frequency_hz': frequency_hz,
            'propagation_speed': propagation_speed,
            'working': f'{propagation_speed:.0e} / {frequency_hz:.0e} = {wl:.4f} m'
        }

    def period_from_frequency(self, frequency_hz):
        """Period: T = 1/f"""
        t = 1 / frequency_hz
        return {
            'period_seconds': t,
            'period_ms': t * 1000,
            'formula': 'T = 1/f',
            'frequency_hz': frequency_hz
        }

    def frequency_from_period(self, period_seconds):
        """Frequency: f = 1/T"""
        f = 1 / period_seconds
        return {
            'frequency_hz': f,
            'formula': 'f = 1/T',
            'period_seconds': period_seconds
        }

    def bandwidth_composite(self, highest_freq, lowest_freq):
        """Bandwidth of composite signal: BW = f_highest - f_lowest"""
        bw = highest_freq - lowest_freq
        return {
            'bandwidth_hz': bw,
            'formula': 'BW = f_highest - f_lowest',
            'highest_freq': highest_freq,
            'lowest_freq': lowest_freq
        }

    # ============ BIT / BYTE CONVERSIONS ============

    def bits_to_bytes(self, bits):
        return {'bytes': bits / 8, 'bits': bits}

    def bytes_to_bits(self, num_bytes):
        return {'bits': num_bytes * 8, 'bytes': num_bytes}

    def transmission_time(self, data_bits, bitrate_bps):
        """Time to transmit: t = data_size / bitrate"""
        t = data_bits / bitrate_bps
        return {
            'time_seconds': t,
            'time_ms': t * 1000,
            'formula': 't = data_size / bitrate',
            'data_bits': data_bits,
            'bitrate_bps': bitrate_bps
        }

    # ============ VERIFICATION ============

    def verify(self, formula_name, student_answer, tolerance=0.01, **kwargs):
        """
        Verify a student's numerical answer against the correct calculation.

        Args:
            formula_name: name of the method to call (e.g., 'shannon_capacity')
            student_answer: the student's numerical answer
            tolerance: relative tolerance for floating point comparison (default 1%)
            **kwargs: arguments to pass to the formula method

        Returns:
            dict with 'correct', 'expected', 'student', 'difference', and full calculation
        """
        method = getattr(self, formula_name, None)
        if method is None:
            return {'error': f'Unknown formula: {formula_name}'}

        result = method(**kwargs)

        # Find the primary result value (first numeric value in the result)
        expected = None
        for key, val in result.items():
            if isinstance(val, (int, float)) and key not in ('snr', 'bandwidth_hz', 'n_devices', 'levels', 'bits', 'frequency_hz', 'propagation_speed', 'period_seconds', 'highest_freq', 'lowest_freq', 'data_bits', 'bitrate_bps'):
                expected = val
                break

        if expected is None:
            return {'error': 'Could not determine expected value'}

        if expected == 0:
            correct = (student_answer == 0)
        else:
            correct = abs(student_answer - expected) / abs(expected) <= tolerance

        return {
            'correct': correct,
            'expected': expected,
            'student': student_answer,
            'difference': abs(student_answer - expected),
            'calculation': result
        }


if __name__ == '__main__':
    mv = MathVerifier()

    print("=== Mesh Cables ===")
    print(mv.mesh_cables(15))

    print("\n=== Shannon Capacity ===")
    print(mv.shannon_capacity(2_000_000, 15))

    print("\n=== Nyquist Bit Rate ===")
    print(mv.nyquist_bitrate(3000, 4))

    print("\n=== Verification ===")
    print(mv.verify('shannon_capacity', 8_000_000, bandwidth_hz=2_000_000, snr=15))
    print(mv.verify('mesh_cables', 100, n_devices=15))
