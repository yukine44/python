import subprocess

# List IP yang akan diblokir
ip_list = [
    '192.168.1.100',
    '10.0.0.5',
    '172.16.0.10'
    # tambahkan IP lain sesuai kebutuhan
]

for ip in ip_list:
    # Blokir incoming traffic
    subprocess.run(['sudo', 'iptables', '-A', 'INPUT', '-s', ip, '-j', 'DROP'])
    # Blokir outgoing traffic
    subprocess.run(['sudo', 'iptables', '-A', 'OUTPUT', '-d', ip, '-j', 'DROP'])

print(f"Berhasil memblokir {len(ip_list)} alamat IP")