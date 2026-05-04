# CS/IT Formula Reference — UniAssist Pro v1.0.0

Quick-reference sheet for the formulas used in CS601 Data Communication and related courses.
All formulas are implemented in `shared/scripts/math_verifier.py` for programmatic verification.

---

## Network Topology

### Mesh Topology — Number of Cables (Duplex Links)
```
Cables = n(n - 1) / 2
```
- **n** = number of devices
- Example: 15 devices → 15 × 14 / 2 = **105 cables**

### Mesh Topology — I/O Ports per Device
```
Ports per device = n - 1
```
- Each device connects to every other device
- Example: 15 devices → each device needs **14 ports**

---

## Data Rate and Channel Capacity

### Nyquist Bit Rate (Noiseless Channel)
```
BitRate = 2 × B × log₂(L)
```
- **B** = bandwidth in Hz
- **L** = number of signal levels
- Assumes a **noiseless** (theoretical) channel
- Example: B = 3000 Hz, L = 4 → 2 × 3000 × log₂(4) = 2 × 3000 × 2 = **12,000 bps**

### Shannon Capacity (Noisy Channel)
```
C = B × log₂(1 + SNR)
```
- **B** = bandwidth in Hz
- **SNR** = signal-to-noise ratio (linear, not dB)
- Gives the **maximum theoretical** capacity
- Example: B = 2 MHz, SNR = 15 → 2,000,000 × log₂(16) = 2,000,000 × 4 = **8,000,000 bps = 8 Mbps**

### SNR in Decibels
```
SNR_dB = 10 × log₁₀(SNR)
```
- Convert back: SNR = 10^(SNR_dB / 10)
- Example: SNR = 100 → 10 × log₁₀(100) = 10 × 2 = **20 dB**

---

## Signal Properties

### Wavelength
```
λ = c / f
```
- **c** = propagation speed (≈ 3 × 10⁸ m/s in vacuum)
- **f** = frequency in Hz
- Example: f = 100 MHz → 3 × 10⁸ / 10⁸ = **3 meters**

### Period and Frequency
```
T = 1 / f
f = 1 / T
```
- **T** = period in seconds
- **f** = frequency in Hz

### Bandwidth of Composite Signal
```
BW = f_highest - f_lowest
```
- The range of frequencies contained in the signal

---

## Bit and Byte Conversions

### Signal Levels and Bits
```
bits per level = log₂(L)
L = 2^bits
```
- **L** = number of signal levels
- Example: 8 levels → log₂(8) = **3 bits per level**

### Transmission Time
```
t = data_size (bits) / bitrate (bps)
```
- Example: 1,000,000 bits at 1 Mbps → 1,000,000 / 1,000,000 = **1 second**

---

## TCP/IP Protocol Suite (5 Layers)

| Layer | Name | PDU | Key Protocols |
|-------|------|-----|---------------|
| 5 | Application | Message | HTTP, SMTP, FTP, DNS |
| 4 | Transport | Segment | TCP, UDP |
| 3 | Network | Packet/Datagram | IP, ICMP, ARP |
| 2 | Data Link | Frame | Ethernet, Wi-Fi |
| 1 | Physical | Bit | Signals on the medium |

## OSI Model (7 Layers)

| Layer | Name | Function |
|-------|------|----------|
| 7 | Application | User interface, network services |
| 6 | Presentation | Encryption, compression, translation |
| 5 | Session | Session management, synchronization |
| 4 | Transport | End-to-end delivery, segmentation |
| 3 | Network | Logical addressing, routing |
| 2 | Data Link | Physical addressing, framing |
| 1 | Physical | Bit transmission on the medium |

---

## Quick Conversion Table

| From | To | Formula |
|------|----|---------|
| Bytes | Bits | × 8 |
| Bits | Bytes | ÷ 8 |
| KB | Bytes | × 1,024 |
| MB | KB | × 1,024 |
| Gbps | Mbps | × 1,000 |
| MHz | Hz | × 1,000,000 |
| ms | seconds | ÷ 1,000 |
| μs | seconds | ÷ 1,000,000 |
