import math

def largestRepackedPacket(packets):
    carry = 0
    max_packet = 0

    for size in packets:
        size += carry
        # largest power of 2 <= size
        largest_power = 1 << (size.bit_length() - 1)
        max_packet = max(max_packet, largest_power)
        carry = size - largest_power

    return max_packet

# Driver code
n = int(input(). strip())
packets = [int(input(). strip()) for _ in range(n)]
print(largestRepackedPacket(packets))