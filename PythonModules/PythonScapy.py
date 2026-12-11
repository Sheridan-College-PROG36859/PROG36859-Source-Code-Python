# ScaPy
# - A powerful library for manipulating, analyzing and forging network traffic 
#   packets.
# - Commonly utilized in cybersecurity and network engineering to 
#   perform various security tasks such as packet sniffing and crafting.
# - It can handle low-level networking bytes while using clean Python 
#   syntax.
# - It is important to run ScaPy with super privileges (e.g., administrator 
#   or root) to interact directly with hardware interface.
# - It promotes creating fast port scanners and ping sweeps.
# - It helps forging malicious packets.
# - It is an example of bridging between Python automation and raw network 
#   engineering.

# PCAP (Packet Capture) data is raw network traffic recorded as data packets travel across a network.
# ARP (Address Resolution Protocol)

import scapy.all as scapy

def CreatePacket():
    # Stack IP, TCP, and a raw payload
    # Use / to combine layers and .show() to view all header fields.
    packet = scapy.IP(dst="8.8.8.8") / scapy.TCP(dport=80, flags="S") / scapy.Raw(load="Hello")
    # Display detailed packet structure
    packet.show()

def ScanNetwork(ip_range):
    # Create an Ethernet broadcast frame and an ARP request packet
    arp_request = scapy.ARP(pdst=ip_range)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = broadcast / arp_request

    # Send the packet and capture answered responses (srp = send and receive at Layer 2)
    # answered, _ = scapy.srp(packet, timeout=2, iface="YOUR INTERFACE NAME", verbose=False)
    # answered, _ = scapy.srp(packet, timeout=2, iface="Killer E2600 Gigabit Ethernet Controller", verbose=False)
    answered, _ = scapy.srp(packet, timeout=2, iface="Killer(R) Wi-Fi 6 AX1650i 160MHz Wireless Network Adapter (201NGW)", verbose=False)

    devices = []
    for sent, received in answered:
        devices.append({"ip": received.psrc, "mac": received.hwsrc})
        pass

    print(f"Found {len(devices)} active devices:\n")
    print("IP Address\t\tMAC Address")
    print("-" * 40)
    for device in devices:
        print(f"{device['ip']}\t\t{device['mac']}")
        pass

    pass

def Ping(dest):
    # Send an ICMP echo request and wait 2 seconds for a reply
    reply = scapy.sr1(scapy.IP(dst=dest) / scapy.ICMP(), timeout=2, verbose=0)
    if reply:
        print(f"Host is up! Reply from {reply.src}")
    else:
        print("No response.")

def SniffPackets():
    # change your iface to be one of yours
    # packets = scapy.sniff(iface="YOUR INTERFACE NAME", count=10)
    # packets = scapy.sniff(iface="Killer E2600 Gigabit Ethernet Controller", count=10)
    packets = scapy.sniff(iface="Killer(R) Wi-Fi 6 AX1650i 160MHz Wireless Network Adapter (201NGW)", count=10)
    packets.summary()
    pass

if __name__ == "__main__":
    scapy.show_interfaces() # prints the list of netwwork interfaces 

    CreatePacket()

    Ping("142.251.152.119") # ping www.google.com
    Ping("8.8.8.8") # Google Public DNS

    SniffPackets() # 

    # # Replace with your local subnet (e.g., "192.168.1.0/24" or "10.0.0.0/24")
    
    ScanNetwork("10.16.192.0/24")
    ScanNetwork("10.16.208.0/24")
    ScanNetwork("10.16.137.0/24")
    
    # ScanNetwork("192.168.1.0/24")