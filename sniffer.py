from scapy.all import sniff, IP

def packet_callback(packet):
    # Check if the packet has an IP layer
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto
        
        print(f"\n[+] New Packet: {src_ip} -> {dst_ip} | Protocol: {proto}")
        
        # Display payload if it exists
        if packet.haslayer('Raw'):
            payload = packet['Raw'].load
            print(f"    Payload: {payload}")

print("[*] Starting network sniffer... Press Ctrl+C to stop.")
# Sniff traffic (adjust count to capture more, or remove count for infinite sniffing)
sniff(prn=packet_callback, count=0)
